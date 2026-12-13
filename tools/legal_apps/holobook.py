"""Holobook: config for tools/gen_legal_apps.py. Facts: Holobook 0.1.0 (1) at SeizeRepo ceo/holobook-0.1.0.
Scans Riftbound, One Piece, and Pokemon trading cards on-device with Apple Vision (camera frames never leave
the iPhone), stores the collection in SwiftData + optional iCloud (iCloud.com.seizeapps.holobook), fetches
signed catalog feeds and TCGplayer market prices via a Supabase Edge Function guarded by Apple App Attest
(no account), loads Pokemon metadata from TCGdex and card artwork from public CDNs, uses StoreKit 2 for
purchases, and runs RevenueCat in analytics-only mode in Release builds on real devices."""
from .common import terms, rights, revenuecat

# Foundry palette from HolobookThemes.swift: obsidian #071311, Gleam teal #3FD0B4, warm bone #F2EBDD. Zero purple.
APP = dict(
    slug='holobook', name='Holobook', icon='media/icon-256.png',
    appStoreUrl='https://apps.apple.com/app/id0000000000',
    live=False,
    email='hello@seizeapps.com', publisher='Izotz Cristobal Mota (Seize Apps)',
    updated_en='December 13, 2026',
    theme=dict(
        light=dict(mark='#1B7F6E', bg='#F7F5F0', fg='#0E1C19', muted='#4A5D58', line='#D9DFDC'),
        dark=dict(mark='#3FD0B4', bg='#071311', fg='#F2EBDD', muted='#A2B5AE', line='#17302B'),
    ),
    pages={},
)

PRIVACY = r'''
<h1>Privacy Policy</h1>
<p class="updated">Last updated: @updated@</p>
<p class="summary"><strong>The short version:</strong> Holobook scans Riftbound, One Piece and Pok&eacute;mon trading cards on your iPhone. Camera frames never leave your device, there is no account, no advertising and no tracking. Your collection lives on your iPhone and, if enabled, in your private iCloud container. Holobook connects to the internet only to update signed card catalogs, fetch market prices (verified with Apple App Attest, no account), load card artwork, handle Apple StoreKit purchases, and record purchase bookkeeping with RevenueCat.</p>

<h2>Who is responsible</h2>
<p>Holobook ("Holobook: TCG Card Scanner") is published on the App Store by <strong>Izotz Cristobal Mota</strong> (Seize Apps), Basque Country, Spain, who is the data controller for the app ("we", "us"). Contact for anything about your data: @mail@.</p>

<h2>What stays on your iPhone and in your iCloud</h2>
<p>Your binders, scanned copies, quantities, notes, wishlists, price snapshots, and app preferences are stored on your iPhone in SwiftData. When iCloud Sync is on (enabled by default, opt-out in Settings), Apple syncs that collection through your private iCloud container (<code>iCloud.com.seizeapps.holobook</code>). We cannot see your collection or your iCloud data. Deleting Holobook removes the local container; you can manage or delete iCloud data at any time in iOS Settings &rsaquo; Apple Account &rsaquo; iCloud.</p>

<h2>Camera and photos</h2>
<p>Holobook asks for camera permission only when you scan cards, and photo library access only when you choose to scan from an existing photo. Recognition runs entirely on your iPhone using Apple Vision and the bundled or signed catalog; camera frames and photos are never uploaded to our servers or to any AI service. Declining camera access leaves Search, Photo import, Collection, and Value usable.</p>

<h2>Catalogs, prices, and card artwork</h2>
<ul>
<li><strong>Signed catalog feed &amp; price service (Supabase + App Attest).</strong> To keep sets and market prices current, Holobook contacts our Supabase backend (<a href="https://supabase.com/privacy" rel="noopener">supabase.com/privacy</a>). Requests carry card identifiers and an Apple App Attest assertion proving the call comes from a genuine copy of Holobook; no account, name, email, or collection inventory is sent. Like any web host, Supabase sees your IP address in standard request logs.</li>
<li><strong>Card metadata &amp; artwork.</strong> Pok&eacute;mon card details use the open TCGdex database (<a href="https://tcgdex.dev" rel="noopener">tcgdex.dev</a>). Card artwork is loaded at runtime from public publisher and marketplace CDNs (such as Riot Games and TCGplayer) and cached locally by iOS; it is never bundled or modified.</li>
<li><strong>Widgets &amp; Live Activity.</strong> Home Screen widgets and bulk-scan Live Activities read only a local App Group snapshot on your device and make no network calls of their own.</li>
</ul>

<h2>No ads, no tracking</h2>
<p>Holobook contains no advertising SDK, does not request App Tracking Transparency permission, and does not track you across apps or websites.</p>

<h2>Purchases</h2>
<p>Scanning (single and bulk), every supported catalog, daily reference prices, search, one binder per game, wishlist, JSON/CSV backup, and iCloud sync are free. Holobook Pro (monthly, yearly with an eligible 1-week free trial for new subscribers, or one-time lifetime with Family Sharing) unlocks unlimited binders, portfolio value history, price history charts, widgets and bulk Live Activity, custom color themes, Pull Night celebration, and TCGplayer CSV export. An optional Tip Jar in Settings supports development and unlocks no features. Apple processes all payments via StoreKit 2; we never receive your name, email, or payment details.</p>

__RC__

<h2>Writing to us</h2>
<p>Suggest a Feature and Report a Bug open a draft in your own Mail app addressed to @email@. Nothing is sent unless you choose to send it, and we use your email only to read and reply.</p>

<h2>Deleting your data</h2>
<p>Delete cards or binders inside Holobook, export your collection as JSON or CSV at any time, or delete the app and its iCloud data in iOS Settings. Because we hold no user accounts or collection records on our servers, deleting the app removes your data from your device. To request deletion of RevenueCat purchase bookkeeping records, write to @mail@.</p>

<h2>Children</h2>
<p>Holobook is not directed at children under 13 and is not in the App Store Kids Category. It does not ask anyone for a name or email address.</p>

__RIGHTS__

<h2>Changes</h2>
<p>If this policy changes, the updated version will be published on this page with a new date.</p>

<h2>Contact</h2>
<p>@mail@</p>
'''

PRIVACY = PRIVACY.replace('__RC__', revenuecat(
    'Holobook',
    'product, price, dates and Apple\'s transaction data',
    'your collection, scanned cards, camera frames, name or email',
    extra='When the Pro screen opens, Holobook also records basic funnel steps (sheet opened, buy tapped, bought, cancelled, pending, failed, restore started/succeeded/failed) with the product identifier. It checks your existing StoreKit history once per install and tags the install as App Store or TestFlight. The library runs only in release builds on a real device. ',
    where='Whenever Holobook runs on your device')).replace('__RIGHTS__', rights(
    'Holobook stores your collection only on your device and in your own iCloud container, so we hold no personal collection data about you. For RevenueCat purchase bookkeeping records or emails you sent us, write to us.',
    'The legal basis for purchase records is performance of the purchase and our legitimate interest in tracking sales. '))

TERMS = terms('Holobook: TCG Card Scanner', 'Holobook', 'Izotz Cristobal Mota (Seize Apps)', [
    ('Unofficial fan-made software &amp; trademarks',
     '<p>Card names, set names, game terminology, and card artwork belong to their respective owners, including Riot Games (Riftbound), Bandai (One Piece Card Game), and The Pok&eacute;mon Company International / Nintendo (Pok&eacute;mon TCG). Holobook is independent, unofficial fan-made software and is not produced by, endorsed by, or affiliated with Riot Games, Bandai, Nintendo, The Pok&eacute;mon Company International, or TCGplayer.</p>'),
    ('Market prices',
     '<p>Market values shown in Holobook are informational reference prices (such as TCGplayer market prices supplied via JustTCG) stamped with their source and snapshot date. Prices can lag, vary by condition or marketplace, or be unavailable ("unpriced"). Holobook is not a marketplace, broker, or appraisal guarantee, and you are responsible for verifying prices before buying, selling, or trading cards.</p>'),
    ('Holobook Pro &amp; Tip Jar',
     '<p>Holobook\'s core scanner, catalogs, daily reference prices, single binder per game, wishlist, search, iCloud sync, and JSON/CSV backup are free. Holobook Pro is offered as an optional monthly or yearly auto-renewable subscription (yearly may include a 1-week free trial for eligible new subscribers, automatically renewing unless cancelled at least 24 hours before the end of the current period in iOS Settings &rsaquo; Apple Account &rsaquo; Subscriptions) or a one-time Lifetime unlock (Family Sharing on). Optional Tip Jar items unlock no features. Apple handles billing and refunds under App Store terms.</p>'),
    ('Acceptable use',
     '<p>Do not reverse-engineer, scrape, overload our price or feed endpoints, bypass App Attest protections, or use Holobook in violation of applicable law or Apple\'s terms.</p>'),
], extra_warranty='Card recognition and reference prices are automated and can occasionally misidentify a printing or lag market shifts; always verify high-value cards and finishes visually before trading or selling. ')

SUPPORT = r'''
<h1>Support</h1>
<p class="updated">Holobook: camera scanner, collection ledger, and dated market values for trading cards.</p>

<h2>Contact</h2>
<p class="contact">@mail@</p>
<p>Write to us about recognition issues, missing printings, pricing questions, or billing help. You can also use Report a Bug in Settings to pre-fill your app version, iOS version, and device model.</p>

<h2>Common questions</h2>

<h3>Which games are supported?</h3>
<p>Holobook 0.1.0 supports Riftbound, One Piece Card Game, and Pok&eacute;mon TCG.</p>

<h3>Do camera frames leave my iPhone?</h3>
<p>No. Card recognition runs on-device using Apple Vision. Your camera stream and photos are never uploaded.</p>

<h3>Why does a card say "Reference" or "Unpriced"?</h3>
<p>Holobook shows the exact date and source of every price. Prices older than 24 hours are labelled as reference, prices older than 7 days are flagged stale, and cards without verified market data show as unpriced rather than $0.00.</p>

<h3>How do I restore Holobook Pro or manage a subscription?</h3>
<p>Open Settings &rsaquo; Holobook Pro and tap Restore Purchases. To change or cancel a subscription, open iOS Settings &rsaquo; Apple Account &rsaquo; Subscriptions.</p>

<h3>How do I request a refund?</h3>
<p>Apple handles all App Store billing and refunds at <a href="https://reportaproblem.apple.com" rel="noopener">reportaproblem.apple.com</a>.</p>
'''

APP['pages'] = {
    ('en', 'privacy'): dict(
        title='Holobook · Privacy Policy',
        desc='Holobook privacy policy: on-device camera card scanning, SwiftData/iCloud collection, App Attest price lookup, and analytics-only RevenueCat.',
        body=PRIVACY,
    ),
    ('en', 'terms'): dict(
        title='Holobook · Terms of Use',
        desc='Terms of use and unofficial fan-content notices for Holobook.',
        body=TERMS,
    ),
    ('en', 'support'): dict(
        title='Holobook · Support',
        desc='Support and FAQ for Holobook TCG Card Scanner.',
        body=SUPPORT,
    ),
}
