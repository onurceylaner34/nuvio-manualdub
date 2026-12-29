"""Run from the root of the patched Nuvio source tree before issuing a release."""
from pathlib import Path

main = Path("app/src/main/java/com/nuvio/tv/ui/screens/player")
required = {
    main / "ManualDub.kt": ("selectLanguage", "updateReference", "alignment.estimate", "onVideoSeek",
                             "getInstalledAddons", "enabledScrapers", "calibrate", "DubFrameRate"),
    main / "MpvObservedState.kt": ("MPV_FORMAT_NODE", "time-pos"),
    main / "DubSyncDialog.kt": ("requestSync", "syncOptions"),
    main / "DubAlignment.kt": ("PlaybackPcmListener", "fun estimate", "previous"),
    main / "PlayerScreen.kt": ("dub.rows()", "dub.select(", "dub.externalFrameRate"),
    main / "PlayerRuntimeControllerInitialization.kt": ("dubAlignment.primary",),
    main / "NuvioMpvSurfaceView.kt": ("setExternalAudioMute",),
    Path("app/build.gradle.kts"): ("onurceylaner34", "nuvio-manualdub", ".manualdub"),
}
for file, markers in required.items():
    source = file.read_text(encoding="utf-8")
    for marker in markers:
        if marker not in source:
            raise SystemExit(f"Missing {marker} in {file}")
print("Manual dubbing and sync source checks passed.")
