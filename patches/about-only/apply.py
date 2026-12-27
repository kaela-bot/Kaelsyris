from pathlib import Path
import sys

if len(sys.argv) != 2:
    raise SystemExit('Usage: apply.py <android-project-root>')
root = Path(sys.argv[1]).resolve()

def replace_once(path: Path, old: str, new: str) -> None:
    source = path.read_text()
    count = source.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one match in {path}: {count}")
    path.write_text(source.replace(old, new, 1))

about = root / "shared/src/commonMain/kotlin/com/metrolist/shared/ui/screens/AboutContent.kt"
strings = root / "shared/src/commonMain/composeResources/values/strings.xml"

replace_once(
    about,
    '''    val lead: AboutContributor =
        AboutContributor(
            name = "Mo Agamy",
            role = AboutContributorRole.CREATOR,
            githubHandle = "mostafaalagamy",
            sponsorUrl = "https://buymeacoffee.com/mostafaalagamy",
            avatarShape = AboutAvatarShape.COOKIE_9_SIDED,
            favoriteSongVideoId = "Mh2JWGWvy_Y",
        )''',
    '''    val lead: AboutContributor =
        AboutContributor(
            name = "Ahmad Ilyas",
            role = AboutContributorRole.CREATOR,
            githubHandle = "kaela-bot",
            websiteUrl = "https://www.instagram.com/kaelaryas_",
            avatarShape = AboutAvatarShape.COOKIE_9_SIDED,
        )'''
)

replace_once(
    about,
    'AboutCommunityLink(AboutCommunityLinkKind.DISCORD, "https://discord.com/invite/zrdbeRG2Mt"),',
    'AboutCommunityLink(AboutCommunityLinkKind.DISCORD, "https://discord.gg/gy5RPN6C4"),'
)
replace_once(
    about,
    'AboutCommunityLink(AboutCommunityLinkKind.TELEGRAM, "https://t.me/metrolistapp"),',
    'AboutCommunityLink(AboutCommunityLinkKind.TELEGRAM, "https://www.instagram.com/kaelaryas_"),'
)
replace_once(
    about,
    'AboutCommunityLink(AboutCommunityLinkKind.REPOSITORY, "https://github.com/MetrolistGroup/Metrolist"),',
    'AboutCommunityLink(AboutCommunityLinkKind.REPOSITORY, "https://github.com/kaela-bot/Kaelsyris"),'
)
replace_once(
    about,
    'AboutCommunityLinkKind.TELEGRAM -> MetrolistIconsBrand.Telegram',
    'AboutCommunityLinkKind.TELEGRAM -> MetrolistIcons.Outlined.Language'
)

replace_once(
    strings,
    '<string name="credits_creator">Creator of Metrolist</string>',
    '<string name="credits_creator">Creator of Kaelsyris</string>'
)
replace_once(
    strings,
    '<string name="brand_telegram" translatable="false">Telegram</string>',
    '<string name="brand_telegram" translatable="false">Instagram</string>'
)
replace_once(
    strings,
    '<string name="credits_license_desc">Metrolist is licensed under GPL-3.0</string>',
    '<string name="credits_license_desc">Kaelsyris is based on the open-source Metrolist project by Mo Agamy and its contributors, and is licensed under GPL-3.0. Support Kaelsyris via DANA / GoPay: 087896140009.</string>'
)


# The FOSS APK does not use Gradle Build Scan. Avoid resolving the optional
# Develocity plugin during CI; it is unrelated to application compilation.
settings = root / "settings.gradle.kts"
settings_source = settings.read_text()
plugin_block = '''plugins {
    id("com.gradle.develocity") version "4.6.2"
}

develocity {
    buildScan {
        termsOfUseUrl = "https://gradle.com/terms-of-service"
        termsOfUseAgree = "yes"
        val isFossBuild = gradle.startParameter.taskNames.any { it.contains("foss", ignoreCase = true) }
        publishing.onlyIf { System.getenv("CI") != null && !isFossBuild }
    }
}
'''
if settings_source.count(plugin_block) != 1:
    raise SystemExit(f"Expected exactly one Develocity block in {settings}: {settings_source.count(plugin_block)}")
settings.write_text(settings_source.replace(plugin_block, "", 1))

print("Applied About-page-only Kaelsyris branding and disabled optional Develocity Build Scan plugin")
