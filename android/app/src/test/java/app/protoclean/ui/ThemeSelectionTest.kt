package app.protoclean.ui

import android.os.Build
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Dynamic-color scheme-selection logic (deferred-findings ledger row
 * #1, decision #30's revised criteria): ProtoCleanTheme consults
 * useDynamicColorScheme(dynamicColor, Build.VERSION.SDK_INT); these
 * tests pin that predicate's truth table — the Android 12+ gate, the
 * opt-out, and the below-12 / minSdk fallbacks to the static Proto
 * palette. Build.VERSION_CODES constants are compile-time ints
 * (inlined at compile time — no Android runtime call), so the
 * predicate runs on the plain JVM. The dynamicDark/LightColorScheme
 * construction itself reads live system resources and needs a real
 * Android runtime — that visual pass is the recorded device-QA
 * residual (post-release follow-up).
 */
class ThemeSelectionTest {

    @Test
    fun dynamicSchemeOnAndroid12AndNewerWhenPreferenceOn() {
        assertTrue(useDynamicColorScheme(true, Build.VERSION_CODES.S))               // 31 — first Material You release
        assertTrue(useDynamicColorScheme(true, Build.VERSION_CODES.TIRAMISU))       // 33
        assertTrue(useDynamicColorScheme(true, Build.VERSION_CODES.UPSIDE_DOWN_CAKE)) // 34 — compileSdk
    }

    @Test
    fun belowAndroid12FallsBackToProtoPalette() {
        assertFalse(useDynamicColorScheme(true, Build.VERSION_CODES.R))  // 30 — Android 11
        assertFalse(useDynamicColorScheme(true, Build.VERSION_CODES.O))  // 26 — minSdk
    }

    @Test
    fun preferenceOffFallsBackEvenOnAndroid12Plus() {
        assertFalse(useDynamicColorScheme(false, Build.VERSION_CODES.S))
        assertFalse(useDynamicColorScheme(false, Build.VERSION_CODES.UPSIDE_DOWN_CAKE))
    }
}
