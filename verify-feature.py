"""Run from the root of the patched Nuvio source tree before issuing a release."""
from pathlib import Path

main = Path("app/src/main/java/com/nuvio/tv/ui/screens/player")
required = {
    main / "ExoStreamFormatHint.kt": ("exoAdaptiveTypeHint",),
    main / "PlayerBadges.kt": ("matchedPlayerBadges",),
    main / "../../components/StreamBadgeChips.kt": ("StreamLabelBadgeChip", "onError"),
    main / "../../../data/mapper/MetaMapper.kt": ("parseImdbRating",),
    main / "../detail/MetaDetailsViewModel.kt": ("loadMissingImdbRating",),
    main / "MpvDubCorrectionGuard.kt": ("requireIndependentWindow", "pendingVerification"),
    main / 'DubSpeechTracker.kt': ('SileroVad', 'SpeechAnalyzer', 'Dispatchers.Default'),
    main / 'DubRateTracker.kt': ('dubClockMultiplier',),
    main / 'PlayerMediaSourceFactory.kt': ('handleRateLimitExternally',),
    main / 'DubSyncSchedule.kt': ('options.continuous', '600_000L'),
    main / 'audiosync/PlaybackAudioTap.kt': ('onDialoguePcm',),
    main / 'ManualDub.kt': ('selectLanguage', 'updateReference', 'alignment.estimate', 'onVideoSeek',
                              'getInstalledAddons', 'enabledScrapers', 'calibrate', 'DubFrameRate',
                              'Speech alignment verified', 'Dub HTTP 429', 'MPV reference format retry', 'blocked'),

    main / "MpvObservedState.kt": ("MPV_FORMAT_NODE", "time-pos"),
    main / "DubSyncDialog.kt": ("requestSync", "syncOptions"),
    main / "DubWideMatcher.kt": ("MAX_SHIFT", "SECOND_START", "MIN_OVERLAP"),
    main / "DubAlignment.kt": ("PlaybackPcmListener", "strict: Boolean = false", "previous"),
    main / "PlayerScreen.kt": ("dub.rows()", "dub.select(", "dub.externalFrameRate", "NuvioTheme.colors.Secondary"),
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
