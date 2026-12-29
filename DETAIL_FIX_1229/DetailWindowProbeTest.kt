package com.yujian.ai.ui.recorddetail

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Paint
import android.net.Uri
import android.os.SystemClock
import android.view.WindowInsets
import androidx.activity.ComponentActivity
import androidx.compose.runtime.mutableStateOf
import androidx.compose.ui.test.*
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.core.view.WindowCompat
import androidx.test.platform.app.InstrumentationRegistry
import com.yujian.ai.catches.RemoteCatch
import com.yujian.ai.ui.theme.YujianTheme
import java.io.File
import org.junit.Rule
import org.junit.Test

// API 35 and 36. Mount the production page and editor. No account, network photo or camera.
class DetailWindowProbeTest {
    @get:Rule val ui = createAndroidComposeRule<ComponentActivity>()
    private val inst get() = InstrumentationRegistry.getInstrumentation()
    private val out get() = File(inst.targetContext.filesDir, "detail_probe").apply { mkdirs() }
    private fun mount() {
        ui.runOnUiThread { WindowCompat.setDecorFitsSystemWindows(ui.activity.window, false) }
        val file = File(inst.targetContext.cacheDir, "ac1-probe.webp")
        inst.context.assets.open("ac1-probe.webp").use { input ->
            file.outputStream().use { stream -> input.copyTo(stream) }
        }
        val record = RemoteCatch(id="probe",imageUrl=Uri.fromFile(file).toString(),
            speciesId="mandarin_fish",speciesName="鳜鱼",confidence=.96f,modelVersion="fixture",
            capturedAt="2026-12-27T16:48:00+08:00",createdAt="2026-12-27T08:48:00Z",
            lengthCm=21f,weightKg=1.6f,location="示例湖东岸")
        val target = mutableStateOf<CatchEditTarget?>(null)
        ui.setContent {
            YujianTheme {
                FishRecordDetailScreen(
                    ownerScope="guest:isolated-test",uiState=FishRecordDetailUiState.Success(record),
                    imageUrlFor={ record.imageUrl },bsideUrlFor={ null },accessToken="",
                    onBack={},onRetry={},onOpenFishGuide={},onShare={},onAddMedia={},
                    onContinuePhoto={},onRecordVideo={},onGenerateMemory=null,onRefreshBsideStatus={true},
                    onEditRecord={ target.value=CatchEditTarget.ALL },
                    onQuickEdit={ _, t -> target.value=t },
                    recordEditor=if (target.value==null) null else ({
                        rememberRecordEditor(record=record,speciesCatalog=emptyList(),
                            onDismiss={ target.value=null },onSave={ false },
                            initialTarget=target.value ?: CatchEditTarget.ALL)
                    }),
                )
            }
        }
        SystemClock.sleep(1600)
    }
    private fun snap(name:String) {
        ui.waitForIdle()
        SystemClock.sleep(850)
        val state = ui.runOnIdle {
            val v = ui.activity.window.decorView
            val a = IntArray(2)
            v.getLocationOnScreen(a)
            val ins = checkNotNull(v.rootWindowInsets)
            listOf(SystemClock.elapsedRealtime(),v.width,v.height,a[1],v.scrollY,
                ins.getInsets(WindowInsets.Type.ime()).bottom,
                ins.getInsets(WindowInsets.Type.systemBars()).bottom, v.resources.displayMetrics.density)
        }
        val keys = listOf("fish_record_save_button","fish_record_cancel_button","detail_edit_button","detail_numeric_dock","detail_species_button",
            "detail_time_cell","detail_location_cell","fish_record_story_input","detail_note_edit_button")
        val f = File(out,name + ".tsv")
        f.writeText("elapsed_ms\tw\th\troot_y\tpan_y\time\tbars\tdensity\n"+state.joinToString("\t")+"\n")
        keys.forEach { k ->
            ui.onAllNodesWithTag(k,useUnmergedTree=true).fetchSemanticsNodes().forEach {
                val b = it.boundsInRoot
                f.appendText(listOf(k,b.left,b.top,b.right,b.bottom).joinToString("\t")+"\n")
            }
        }
        val encoded = android.util.Base64.encodeToString(f.readBytes(),android.util.Base64.NO_WRAP)
        inst.sendStatus(2, android.os.Bundle().apply { putString("detail_frame",name+"|"+encoded) })
        // Keep the state stable for the ADB screenshot. Time is not used for performance claims.
        SystemClock.sleep(2700)
    }
    @Test fun metrics() {
        mount()
        snap("01_browse")
        ui.onNodeWithTag("detail_edit_button").performClick()
        snap("02_edit")
        ui.onNodeWithText("鱼体长度").performScrollTo().performClick()
        snap("03_length")
        ui.onNodeWithText("鱼体重量").performScrollTo().performClick()
        snap("04_weight")
        inst.sendKeyDownUpSync(android.view.KeyEvent.KEYCODE_BACK)
        snap("05_done")
    }
    @Test fun story() {
        mount()
        ui.onNodeWithTag("detail_note_edit_button").performScrollTo().performClick()
        snap("06_story_auto")
        ui.onNodeWithTag("fish_record_story_input").performClick()
        snap("07_story_tap")
        ui.onNodeWithTag("fish_record_story_input").performTextInput("QA 12")
        snap("08_story_text")
        inst.sendKeyDownUpSync(android.view.KeyEvent.KEYCODE_BACK)
        snap("09_story_back")
    }
}
