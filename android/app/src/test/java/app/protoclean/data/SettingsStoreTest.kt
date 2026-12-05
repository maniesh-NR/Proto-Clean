package app.protoclean.data

import androidx.datastore.preferences.core.PreferenceDataStoreFactory
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.cancelAndJoin
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import java.io.File

/**
 * Dynamic-color preference persistence (deferred-findings ledger row
 * #1, verified under the owner-revised acceptance criteria of
 * decision #30): default value, enable/disable round-trips, the
 * missing-key fallback, and persistence across DataStore recreation —
 * the persistence-layer equivalent of "toggle in Settings, force-kill
 * the app, relaunch". Each test injects a file-backed
 * PreferenceDataStoreFactory store through the SettingsStore test
 * seam; no Android runtime is needed. The on-device visual pass
 * (wallpaper-derived scheme actually applied on a live Android 12+
 * device) remains the recorded post-release follow-up — these tests
 * verify the persistence and reload behavior the existing JVM test
 * infrastructure can express.
 *
 * Execution venue: gradle testDebugUnitTest (the CI android-compile
 * job); the development sandbox carries no Android SDK/gradle.
 */
class SettingsStoreTest {

    @get:Rule
    val tmp = TemporaryFolder()

    /**
     * A fresh SettingsStore over its own DataStore + scope, backed by
     * [file]. The scope is returned so a test can shut the store down
     * before recreating another one over the same file.
     */
    private fun newStore(file: File): Pair<SettingsStore, CoroutineScope> {
        val scope = CoroutineScope(Job() + Dispatchers.IO)
        val dataStore = PreferenceDataStoreFactory.create(
            scope = scope, produceFile = { file })
        return SettingsStore(dataStore) to scope
    }

    /** Fully stop the DataStore actor so the file lock is released. */
    private suspend fun CoroutineScope.shutdown() {
        coroutineContext[Job]!!.cancelAndJoin()
    }

    @Test
    fun freshInstallDefaultsToDynamicColorOn() {
        runBlocking {
            // First launch, no keys written: the read maps the absent
            // `dynamic_color` key through `?: true`. This is both the
            // AppSettings default and the missing-key fallback — any
            // update() write materializes every key, so the absent-key
            // branch only exists pre-first-update (fresh install).
            val (store, scope) = newStore(File(tmp.newFolder(), "s.preferences_pb"))
            assertTrue(AppSettings().dynamicColor)
            assertTrue(store.current().dynamicColor)
            scope.shutdown()
        }
    }

    @Test
    fun disablingPersistsAndIsReadBack() {
        runBlocking {
            val (store, scope) = newStore(File(tmp.newFolder(), "s.preferences_pb"))
            store.update { it.copy(dynamicColor = false) }
            assertFalse(store.current().dynamicColor)
            scope.shutdown()
        }
    }

    @Test
    fun reEnablingFromDisabledPersists() {
        runBlocking {
            val (store, scope) = newStore(File(tmp.newFolder(), "s.preferences_pb"))
            store.update { it.copy(dynamicColor = false) }
            store.update { it.copy(dynamicColor = true) }
            assertTrue(store.current().dynamicColor)
            scope.shutdown()
        }
    }

    @Test
    fun dynamicColorSurvivesDataStoreRecreationBothDirections() {
        runBlocking {
            // The force-kill + relaunch simulation at the persistence
            // layer: write OFF, fully shut the store down (scope cancel
            // + join), create a NEW DataStore over the SAME file and
            // read OFF back; then flip ON through the recreated store
            // and verify again — both directions across recreation.
            val file = File(tmp.newFolder(), "s.preferences_pb")
            run {
                val (store, scope) = newStore(file)
                store.update { it.copy(dynamicColor = false) }
                assertFalse(store.current().dynamicColor)
                scope.shutdown()
            }
            run {
                val (store, scope) = newStore(file)
                assertFalse(store.current().dynamicColor)
                store.update { it.copy(dynamicColor = true) }
                scope.shutdown()
            }
            run {
                val (store, scope) = newStore(file)
                assertTrue(store.current().dynamicColor)
                scope.shutdown()
            }
        }
    }

    @Test
    fun updatePreservesDynamicColorWhenOtherFieldsChange() {
        runBlocking {
            // update() re-reads every persisted key before applying the
            // transform — a change to an unrelated field must not
            // disturb the dynamic-color preference. The Settings
            // toggle writes through exactly this path
            // (AppViewModel.updateSettings -> settings.update).
            val (store, scope) = newStore(File(tmp.newFolder(), "s.preferences_pb"))
            store.update { it.copy(dynamicColor = false, username = "qa") }
            assertEquals("qa", store.current().username)
            assertFalse(store.current().dynamicColor)
            store.update { it.copy(username = "qa2") }
            assertFalse(store.current().dynamicColor)
            scope.shutdown()
        }
    }
}
