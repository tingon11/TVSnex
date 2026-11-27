package com.tvsnex.agent

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.util.Log

/**
 * Stop dal PC senza aprire l'app sulla TV:
 *   adb shell am broadcast -n com.tvsnex.agent/.ControlReceiver -a com.tvsnex.agent.STOP
 * Protetto dal permesso DUMP (nel manifest): lo ha la shell di adb, non le altre app.
 */
class ControlReceiver : BroadcastReceiver() {
    override fun onReceive(ctx: Context, intent: Intent) {
        if (intent.action != CaptureService.ACTION_STOP) return
        if (!CaptureService.isRunning) return
        try {
            // il servizio è in foreground: startService è permesso anche da un receiver
            ctx.startService(Intent(ctx, CaptureService::class.java).setAction(CaptureService.ACTION_STOP))
        } catch (e: Exception) {
            Log.w("TVSnex", "stop dal PC non riuscito: $e")
        }
    }
}
