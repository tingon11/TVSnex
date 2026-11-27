package com.tvsnex.agent

import android.content.Context
import android.graphics.Canvas
import android.graphics.Paint
import android.graphics.PixelFormat
import android.graphics.RectF
import android.os.Build
import android.provider.Settings
import android.util.Log
import android.util.TypedValue
import android.view.Gravity
import android.view.View
import android.view.WindowManager

/**
 * Icona della VPN (chiave + "VPN") in basso a sinistra, sopra qualsiasi app, finché il
 * monitoraggio è attivo. Stato e connessioni si vedono solo sul PC. L'icona di sistema della VPN
 *    sta dove la mette la TV (barra di stato, spesso nascosta sulle TV): un'app non può
 *    spostarla, quindi TVSnex disegna la propria.
 *
 *  - Android 8+: finestra TYPE_APPLICATION_OVERLAY; prima: TYPE_PHONE (stesso effetto).
 *  - FLAG_NOT_FOCUSABLE + FLAG_NOT_TOUCHABLE: non prende mai il focus, quindi il
 *    telecomando continua a comandare l'app in primo piano.
 *  - Serve il permesso "mostra sopra altre app" (SYSTEM_ALERT_WINDOW). Su molte TV
 *    manca la schermata per concederlo: il tool PC lo concede con
 *    `appops set com.tvsnex.agent SYSTEM_ALERT_WINDOW allow`.
 *
 * Tutti i metodi vanno chiamati dal thread principale.
 */
class OverlayController(private val ctx: Context) {
    private val wm = ctx.getSystemService(Context.WINDOW_SERVICE) as WindowManager
    private var badge: View? = null

    val isShown: Boolean get() = badge != null

    private fun dp(v: Int) = TypedValue.applyDimension(TypedValue.COMPLEX_UNIT_DIP, v.toFloat(), ctx.resources.displayMetrics).toInt()

    /** Mostra l'icona della VPN. Ritorna false se manca il permesso o la TV la rifiuta.
     *  (Il riquadro con stato e connessioni in alto a sinistra è stato tolto: copriva funzioni della TV.) */
    fun show(): Boolean {
        if (badge != null) return true
        if (!canDraw(ctx)) return false
        @Suppress("DEPRECATION")
        val type = if (Build.VERSION.SDK_INT >= 26) WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY
        else WindowManager.LayoutParams.TYPE_PHONE
        showBadge(type)
        return badge != null
    }

    /** Icona della VPN in basso a sinistra (stessi flag del riquadro: niente focus, niente tocchi). */
    private fun showBadge(type: Int) {
        if (badge != null) return
        val v = VpnBadge(ctx, dp(1).toFloat())
        val lp = WindowManager.LayoutParams(
            WindowManager.LayoutParams.WRAP_CONTENT, WindowManager.LayoutParams.WRAP_CONTENT, type,
            WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE or WindowManager.LayoutParams.FLAG_NOT_TOUCHABLE or
                WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN,
            PixelFormat.TRANSLUCENT,
        ).apply {
            gravity = Gravity.BOTTOM or Gravity.START
            x = dp(20); y = dp(16)          // margine per l'overscan, come il riquadro in alto
        }
        try {
            wm.addView(v, lp)
            badge = v
        } catch (e: Exception) {
            Log.w(TAG, "icona VPN non mostrata: $e")
        }
    }

    /** Nessun testo sulla TV: stato e connessioni si vedono sul PC. */
    @Suppress("UNUSED_PARAMETER")
    fun update(statusLine: String, recent: List<String>) = Unit

    fun hide() {
        badge?.let { b ->
            badge = null
            try { wm.removeViewImmediate(b) } catch (e: Exception) { Log.w(TAG, "badge remove: $e") }
        }
    }

    companion object {
        private const val TAG = "TVSnex"
        const val MAX_LINES = 5

        fun canDraw(ctx: Context): Boolean =
            Build.VERSION.SDK_INT < 23 || Settings.canDrawOverlays(ctx)
    }
}

/** Icona "chiave + VPN" disegnata a mano (nessuna risorsa, nessun font speciale: va su qualsiasi TV). */
private class VpnBadge(ctx: Context, private val d: Float) : View(ctx) {
    private val bg = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = 0xCC07090C.toInt() }
    private val border = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        color = 0xFF34D399.toInt(); style = Paint.Style.STROKE; strokeWidth = d
    }
    private val key = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        color = 0xFF34D399.toInt(); style = Paint.Style.STROKE; strokeWidth = 2.2f * d; strokeCap = Paint.Cap.ROUND
    }
    private val text = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        color = 0xFF34D399.toInt(); textSize = 13f * d
        typeface = android.graphics.Typeface.create(android.graphics.Typeface.MONOSPACE, android.graphics.Typeface.BOLD)
    }
    private val label = "VPN"
    private val w = (10 + 22 + 6) * d + text.measureText(label) + 10 * d
    private val h = 26 * d

    override fun onMeasure(widthMeasureSpec: Int, heightMeasureSpec: Int) =
        setMeasuredDimension(w.toInt() + 1, h.toInt() + 1)

    override fun onDraw(c: Canvas) {
        val r = RectF(d / 2, d / 2, w - d / 2, h - d / 2)
        c.drawRoundRect(r, 6 * d, 6 * d, bg)
        c.drawRoundRect(r, 6 * d, 6 * d, border)
        // chiave: anello a sinistra, asta orizzontale, due denti
        val cy = h / 2
        val ringX = 10 * d + 5 * d
        c.drawCircle(ringX, cy, 4.5f * d, key)
        val shaftStart = ringX + 4.5f * d
        val shaftEnd = 10 * d + 22 * d
        c.drawLine(shaftStart, cy, shaftEnd, cy, key)
        c.drawLine(shaftEnd - 1 * d, cy, shaftEnd - 1 * d, cy + 4.5f * d, key)
        c.drawLine(shaftEnd - 5.5f * d, cy, shaftEnd - 5.5f * d, cy + 3.5f * d, key)
        val tx = (10 + 22 + 6) * d
        c.drawText(label, tx, cy - (text.descent() + text.ascent()) / 2, text)
    }
}
