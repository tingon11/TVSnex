package com.tvsnex.agent

import android.app.Application
import android.content.Context
import android.content.SharedPreferences
import android.util.Log

/**
 * Application: installa il gestore dei crash.
 *
 * Se un qualsiasi thread dell'app solleva un'eccezione non gestita:
 *  - il motivo viene scritto in logs/crash-*.txt (scaricabile con adb) e nelle preferenze;
 *  - il processo termina (gestore di default di Android). Con lui spariscono
 *    l'overlay (è una finestra di questo processo) e la VPN (il sistema la chiude
 *    quando muore il processo che tiene aperto il TUN);
 *  - il servizio usa START_NOT_STICKY, quindi Android non lo fa ripartire, e
 *    MainActivity non riavvia il monitoraggio subito dopo un crash.
 */
class TvSnexApp : Application() {
    override fun onCreate() {
        super.onCreate()
        val previous = Thread.getDefaultUncaughtExceptionHandler()
        Thread.setDefaultUncaughtExceptionHandler { thread, error ->
            try {
                Log.e(TAG, "crash in ${thread.name}", error)
                val reason = "${error.javaClass.simpleName}: ${error.message ?: ""}".take(200)
                Prefs.get(this).edit()
                    .putLong(Prefs.CRASH_AT, System.currentTimeMillis())
                    .putString(Prefs.CRASH_REASON, reason)
                    .commit()   // commit sincrono: il processo sta per morire
                CaptureService.isRunning = false
                ConnectionLog.writeCrash(this, thread, error)
            } catch (_: Throwable) {
            }
            if (previous != null) previous.uncaughtException(thread, error)
            else { android.os.Process.killProcess(android.os.Process.myPid()); System.exit(10) }
        }
    }

    companion object {
        const val TAG = "TVSnex"
    }
}

/** Preferenze condivise fra activity, servizio e gestore dei crash. */
object Prefs {
    private const val NAME = "tvsnex"
    const val CRASH_AT = "crash_at"
    const val CRASH_REASON = "crash_reason"
    const val LAST_STOP_REASON = "last_stop_reason"

    fun get(ctx: Context): SharedPreferences = ctx.getSharedPreferences(NAME, Context.MODE_PRIVATE)

    /** Crash avvenuto negli ultimi [withinMs] ms (per non riavviare in loop dopo un crash). */
    fun recentCrash(ctx: Context, withinMs: Long = 60_000): String? {
        val p = get(ctx)
        val at = p.getLong(CRASH_AT, 0)
        return if (at > 0 && System.currentTimeMillis() - at < withinMs) p.getString(CRASH_REASON, "?") else null
    }
}
