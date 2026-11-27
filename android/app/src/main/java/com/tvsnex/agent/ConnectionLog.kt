package com.tvsnex.agent

import android.content.Context
import android.util.Log
import org.json.JSONObject
import java.io.BufferedWriter
import java.io.File
import java.io.FileOutputStream
import java.io.OutputStreamWriter
import java.io.PrintWriter
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.concurrent.Executors
import java.util.concurrent.TimeUnit

/**
 * Registro su file della sessione di monitoraggio, scaricabile con adb:
 *
 *   /sdcard/Android/data/com.tvsnex.agent/files/logs/
 *     connections-AAAAMMGG-hhmmss.csv   una riga per connessione (ora, app, dominio, IP, porta)
 *     events-AAAAMMGG-hhmmss.jsonl      tutti gli eventi dello stream (stesso formato inviato al PC)
 *     crash-AAAAMMGG-hhmmss.txt         solo se l'app va in crash
 *
 * Scarico:  adb pull /sdcard/Android/data/com.tvsnex.agent/files/logs
 * (oppure  python pc/tvsnex.py pull).
 *
 * Le scritture avvengono su un thread dedicato, per non rallentare il Forwarder.
 * I file ruotano oltre [MAX_FILE_BYTES]; si tengono al massimo [MAX_TOTAL_BYTES] in tutto.
 */
class ConnectionLog(ctx: Context) {
    val dir: File = logDir(ctx)
    private val stamp = SimpleDateFormat("yyyyMMdd-HHmmss", Locale.US).format(Date())
    private val timeFmt = SimpleDateFormat("yyyy-MM-dd HH:mm:ss", Locale.US)
    private val exec = Executors.newSingleThreadExecutor { r -> Thread(r, "ConnectionLog").apply { isDaemon = true } }
    private var csv: Out? = null
    private var jsonl: Out? = null

    /** Nome del file CSV corrente (per la UI). */
    @Volatile var csvName: String = "connections-$stamp.csv"
        private set

    private inner class Out(val base: String, val ext: String, val header: String?) {
        var part = 1
        var file = File(dir, "$base-$stamp.$ext")
        var w: BufferedWriter = open()
        var size = file.length()

        fun open(): BufferedWriter {
            val isNew = !file.exists()
            val bw = BufferedWriter(OutputStreamWriter(FileOutputStream(file, true), Charsets.UTF_8))
            if (isNew && header != null) { bw.write(header); bw.write("\n") }
            return bw
        }

        fun line(s: String) {
            if (size > MAX_FILE_BYTES) {
                try { w.close() } catch (_: Exception) {}
                part++
                file = File(dir, "$base-$stamp-$part.$ext")
                w = open(); size = 0
                if (base == "connections") csvName = file.name
                prune()
            }
            w.write(s); w.write("\n")
            size += s.length + 1
        }

        fun flush() = try { w.flush() } catch (_: Exception) {}
        fun close() = try { w.close() } catch (_: Exception) {}
    }

    fun open() {
        exec.execute {
            try {
                dir.mkdirs()
                csv = Out("connections", "csv", "time,app,app_label,proto,domain,ip,port,domain_source")
                jsonl = Out("events", "jsonl", null)
                prune()
            } catch (e: Exception) {
                Log.e(TAG, "impossibile aprire il registro in $dir", e)
            }
        }
        flusher.start()
    }

    /** Flush periodico: se la TV si spegne si perdono al massimo un paio di secondi. */
    private val flusher = Thread({
        while (!exec.isShutdown) {
            try { Thread.sleep(2000) } catch (_: InterruptedException) { break }
            try { exec.execute { csv?.flush(); jsonl?.flush() } } catch (_: Exception) { break }
        }
    }, "ConnectionLog-flush").apply { isDaemon = true }

    /** Una riga CSV per connessione. */
    fun connection(tsMs: Long, app: String, label: String, proto: String, domain: String?, ip: String, port: Int, source: String?) {
        val row = listOf(timeFmt.format(Date(tsMs)), app, label, proto, domain ?: "", ip, port.toString(), source ?: "")
            .joinToString(",") { csvField(it) }
        submit { csv?.line(row) }
    }

    /** Un evento dello stream (JSON su una riga). */
    fun event(o: JSONObject) {
        val s = o.toString()
        submit { jsonl?.line(s) }
    }

    fun close() {
        submit { csv?.close(); jsonl?.close() }
        exec.shutdown()
        flusher.interrupt()
        try { exec.awaitTermination(2, TimeUnit.SECONDS) } catch (_: Exception) {}
    }

    private fun submit(r: () -> Unit) {
        try { exec.execute { try { r() } catch (e: Exception) { Log.w(TAG, "log write: $e") } } } catch (_: Exception) {}
    }

    /** Tiene al massimo MAX_TOTAL_BYTES di registri: cancella i più vecchi. */
    private fun prune() {
        val files = dir.listFiles()?.filter { it.isFile }?.sortedByDescending { it.lastModified() } ?: return
        var total = 0L
        for (f in files) {
            total += f.length()
            if (total > MAX_TOTAL_BYTES) f.delete()
        }
    }

    private fun csvField(s: String): String =
        if (s.any { it == ',' || it == '"' || it == '\n' || it == '\r' }) "\"" + s.replace("\"", "\"\"") + "\"" else s

    companion object {
        private const val TAG = "TVSnex"
        private const val MAX_FILE_BYTES = 20L * 1024 * 1024
        private const val MAX_TOTAL_BYTES = 300L * 1024 * 1024

        fun logDir(ctx: Context): File =
            File(ctx.getExternalFilesDir(null) ?: ctx.filesDir, "logs")

        /** Chiamato dal gestore dei crash: scrittura sincrona e senza eccezioni. */
        fun writeCrash(ctx: Context, thread: Thread, error: Throwable) {
            try {
                val dir = logDir(ctx).apply { mkdirs() }
                val stamp = SimpleDateFormat("yyyyMMdd-HHmmss", Locale.US).format(Date())
                PrintWriter(File(dir, "crash-$stamp.txt"), "UTF-8").use { pw ->
                    pw.println("TVSnex crash $stamp, thread ${thread.name}")
                    error.printStackTrace(pw)
                }
            } catch (_: Throwable) {}
        }
    }
}
