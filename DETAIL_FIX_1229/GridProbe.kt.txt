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

// API 36 only. Mount the production page and editor. No account, network photo or camera.
class DetailWindowProbeTest {
    @get:Rule val ui = createAndroidComposeRule<ComponentActivity>()
    private val inst get() = InstrumentationRegistry.getInstrumentation()
    private val out get() = File(inst.targetContext.filesDir, "detail_probe").apply { mkdirs() }
    private val saved = mutableListOf<com.yujian.ai.catches.CatchRecordEditDraft>()
    private fun mount() {
        ui.runOnUiThread { WindowCompat.setDecorFitsSystemWindows(ui.activity.window, false) }
        val file = File(inst.targetContext.cacheDir, "probe.jpg")
        val bmp = Bitmap.createBitmap(1200, 1152, Bitmap.Config.ARGB_8888)
        val c = Canvas(bmp)
        c.drawColor(0xff165974.toInt())
        val paint = Paint(Paint.ANTI_ALIAS_FLAG)
        paint.color = 0xff82d7cc.toInt()
        for (i in 0..10) c.drawRect(i*119f,0f,i*119f+7,1152f,paint)
        paint.color = 0xffffb842.toInt()
        c.drawOval(35f,382f,1165f,742f,paint)
        file.outputStream().use { bmp.compress(Bitmap.CompressFormat.JPEG,96,it) }
        bmp.recycle()
        val record = RemoteCatch(id="probe",imageUrl=Uri.fromFile(file).toString(),
            speciesId="grass_carp",speciesName="草鱼",confidence=.96f,modelVersion="fixture",
            capturedAt="2026-09-25T13:07:00+08:00",createdAt="2026-09-25T05:07:00Z",
            lengthCm=12f,weightKg=1.3f,location="")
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
                            onDismiss={ target.value=null },onSave={ d -> saved += d; false },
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
        val shot = checkNotNull(inst.uiAutomation.takeScreenshot())
        File(out,name+".png").outputStream().use { check(shot.compress(Bitmap.CompressFormat.PNG,100,it)) }
        shot.recycle()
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
    @Test fun draftAndFailure() {
        mount()
        ui.onNodeWithText("鱼体长度").performScrollTo().performClick()
        SystemClock.sleep(650)
        ui.onNodeWithTag("detail_numeric_dock").assertIsDisplayed()
        ui.onNodeWithText("2").performTouchInput { click() }
        ui.onNodeWithText("5").performTouchInput { click() }
        ui.onNodeWithText("鱼体重量").performScrollTo().performClick()
        ui.onNodeWithText("1").performTouchInput { click() }
        ui.onNodeWithText(".").performTouchInput { click() }
        ui.onNodeWithText("7").performTouchInput { click() }
        snap("10_changed")
        ui.onNodeWithTag("fish_record_save_button").assertIsEnabled().performClick()
        snap("11_retained")
        ui.runOnIdle {
            check(saved.size==1)
            val d=saved.single()
            check(d.lengthCm?.toDouble()==25.0 && d.weightKg?.toFloat()==1.7f)
            check(d.capturedAt=="2026-09-25T13:07:00+08:00")
        }
        ui.onNodeWithTag("fish_record_save_button").assertIsDisplayed()
    }
    @Test fun story() {
        mount()
        ui.onNodeWithTag("detail_note_edit_button").performScrollTo().performClick()
        snap("06_story_auto")
        ui.onNodeWithTag("fish_record_story_input").performClick()
        snap("07_story_tap")
        ui.onNodeWithTag("fish_record_story_input").performTextInput("QA 12")
        snap("08_story_text")
        inst.uiAutomation.performGlobalAction(android.accessibilityservice.AccessibilityService.GLOBAL_ACTION_BACK)
        snap("09_story_back")
    }
}
