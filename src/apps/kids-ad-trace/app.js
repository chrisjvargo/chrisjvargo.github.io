(function () {
  "use strict";

  const F_SANS = '-apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif';
  const F_SERIF = 'Georgia, "Times New Roman", Times, serif';
  const F_MONO = 'ui-monospace, "SF Mono", SFMono-Regular, Menlo, Consolas, monospace';

  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  /* -------------------------------------------------------------
   * GRAPHIC 1: EPISODE SPLICE TIMELINE SVG (1020 x 274)
   * ----------------------------------------------------------- */
  function buildTimelineSVG() {
    return `<svg id="svg-timeline" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 290" width="1020" height="290" role="img" aria-label="Episode audio timeline comparing clean master against dynamically stitched listener file">
  <rect x="0" y="0" width="1020" height="290" fill="#ffffff"/>

  <!-- Legend (cleanly left-aligned above bars with generous breathing room) -->
  <rect x="190" y="14" width="12" height="12" rx="2" fill="#e8e3da" stroke="#cfc9be" stroke-width="1"/>
  <text x="208" y="24" font-family='${F_SANS}' font-size="12" fill="#5e5952">Episode audio (46:03)</text>
  <rect x="364" y="14" width="12" height="12" rx="2" fill="#b3242a"/>
  <text x="382" y="24" font-family='${F_SANS}' font-size="12" font-weight="600" fill="#b3242a">Dynamically stitched ads (+8m 07s across 16 slots)</text>

  <!-- Subtle time axis ticks -->
  <g stroke="#ece7df" stroke-width="1">
    <line x1="190" y1="58" x2="190" y2="192"/>
    <line x1="335" y1="58" x2="335" y2="192"/>
    <line x1="480" y1="58" x2="480" y2="192"/>
    <line x1="625" y1="58" x2="625" y2="192"/>
    <line x1="770" y1="58" x2="770" y2="192"/>
    <line x1="915" y1="58" x2="915" y2="192"/>
  </g>
  <g font-family='${F_MONO}' font-size="10.5" fill="#8a847b" text-anchor="middle">
    <text x="190" y="51">0:00</text>
    <text x="335" y="51">10:00</text>
    <text x="480" y="51">20:00</text>
    <text x="625" y="51">30:00</text>
    <text x="770" y="51">40:00</text>
    <text x="915" y="51">50:00</text>
  </g>

  <!-- Row 1: Clean Master (46:03 = 2763s -> 667px) -->
  <text x="16" y="89" font-family='${F_SANS}' font-size="13" font-weight="600" fill="#171715">Clean master</text>
  <text x="16" y="106" font-family='${F_SANS}' font-size="11.5" fill="#6e6961">46:03 · 66.3 MB · 0 ads</text>
  <rect x="190" y="72" width="667" height="36" rx="3" fill="#e8e3da" stroke="#cfc9be" stroke-width="1"/>
  <text x="204" y="94" font-family='${F_SANS}' font-size="12" fill="#5e5952">Original episode uploaded by creator</text>
  <text x="869" y="94" font-family='${F_SANS}' font-size="11.5" fill="#6e6961">Served to crawlers</text>

  <!-- Row 2: Listener File (54:10 = 3250s -> 785px) -->
  <text x="16" y="155" font-family='${F_SANS}' font-size="13" font-weight="600" fill="#171715">Listener file</text>
  <text x="16" y="172" font-family='${F_SANS}' font-size="11.5" font-weight="600" fill="#b3242a">54:10 · 78.0 MB · +8m 07s</text>

  <!-- Exact proportional stitched segments -->
  <rect x="190" y="138" width="22" height="36" rx="2" fill="#b3242a"/>
  <rect x="212" y="138" width="43" height="36" fill="#e8e3da" stroke="#cfc9be" stroke-width="0.75"/>
  <rect x="255" y="138" width="37" height="36" fill="#b3242a"/>
  <rect x="292" y="138" width="467" height="36" fill="#e8e3da" stroke="#cfc9be" stroke-width="0.75"/>
  <rect x="759" y="138" width="37" height="36" fill="#b3242a"/>
  <rect x="796" y="138" width="156" height="36" fill="#e8e3da" stroke="#cfc9be" stroke-width="0.75"/>
  <rect x="952" y="138" width="23" height="36" rx="2" fill="#b3242a"/>
  <rect x="190" y="138" width="785" height="36" rx="3" fill="none" stroke="#171715" stroke-opacity="0.14" stroke-width="1"/>

  <!-- Callout 1: Pre-roll (0:00) -->
  <line x1="201" y1="178" x2="201" y2="212" stroke="#b3242a" stroke-width="1.25"/>
  <circle cx="201" cy="178" r="2.5" fill="#b3242a"/>
  <text x="190" y="228" font-family='${F_SANS}' font-size="12" font-weight="700" fill="#b3242a">0:00 · Pre-roll (3 slots)</text>
  <text x="190" y="245" font-family='${F_SANS}' font-size="11.5" fill="#171715">WSJ: Chumba Casino (Apr. 30)</text>
  <text x="190" y="261" font-family='${F_SANS}' font-size="11.5" fill="#6e6961">Dec. 17: Unapproved GLP-1 ad</text>

  <!-- Callout 2: Mid-roll 1 (2:58) -->
  <polyline points="273,178 273,200 436,200 436,212" fill="none" stroke="#b3242a" stroke-width="1.25"/>
  <circle cx="273" cy="178" r="2.5" fill="#b3242a"/>
  <text x="428" y="228" font-family='${F_SANS}' font-size="12" font-weight="700" fill="#b3242a">2:58 · Mid-roll 1 (5 slots)</text>
  <text x="428" y="245" font-family='${F_SANS}' font-size="11.5" fill="#171715">WSJ: Chumba Casino (Apr. 30)</text>
  <text x="428" y="261" font-family='${F_SANS}' font-size="11.5" fill="#6e6961">Dec. 17: GLP-1 ad &amp; $200K loan</text>

  <!-- Callout 3: Mid-roll 2 (35:11) -->
  <line x1="777" y1="178" x2="777" y2="212" stroke="#9c968d" stroke-width="1"/>
  <circle cx="777" cy="178" r="2.2" fill="#9c968d"/>
  <text x="777" y="228" font-family='${F_SANS}' font-size="11.5" font-weight="600" fill="#5e5952" text-anchor="middle">35:11 · Mid-roll 2</text>
  <text x="777" y="244" font-family='${F_SANS}' font-size="11" fill="#8a847b" text-anchor="middle">5 dynamic ad slots</text>

  <!-- Callout 4: Post-roll (46:03) -->
  <line x1="963" y1="178" x2="963" y2="212" stroke="#9c968d" stroke-width="1"/>
  <circle cx="963" cy="178" r="2.2" fill="#9c968d"/>
  <text x="975" y="228" font-family='${F_SANS}' font-size="11.5" font-weight="600" fill="#5e5952" text-anchor="end">46:03 · Post-roll</text>
  <text x="975" y="244" font-family='${F_SANS}' font-size="11" fill="#8a847b" text-anchor="end">3 dynamic ad slots</text>
</svg>`;
  }

  /* -------------------------------------------------------------
   * GRAPHIC 2: PODCAST AD-REQUEST CHAIN SVG (1020 x 434)
   * ----------------------------------------------------------- */
  const PODCAST_NOTES = {
    listener: {
      cls: "crimson",
      html: "<strong>1. Listener presses Play:</strong> The podcast app or web browser sends only an IP address and User-Agent string. Standard podcast downloads carry no age or COPPA child flag on the wire.",
      meta: "Zero child signal sent"
    },
    podtrac: {
      cls: "",
      html: "<strong>2. Podtrac (dts.podtrac.com):</strong> First redirect hop hosted on Amazon AWS. Logs the download for podcast charts and immediately forwards the request with no-cache headers.",
      meta: "HTTP 302 · AWS us-east-1"
    },
    magellan: {
      cls: "crimson",
      html: "<strong>3. Magellan AI (mgln.ai/e/1393):</strong> Podcast ad-attribution intermediary. Drops a 60-day persistent cross-site cookie (<code>arc_id</code>, <code>SameSite=None</code>) containing a unique UUID on every download of this kids’ show.",
      meta: "HTTP 302 · 60-day UUID cookie"
    },
    libsyn: {
      cls: "",
      html: "<strong>4. Libsyn (traffic.libsyn.com &rarr; delivery-edge.libsyn.com):</strong> Podcast host and real-time ad stitcher. Reads the episode’s 16 ad markers (0:00, 2:58, 35:11, 46:03) and runs live audio auctions for human clients.",
      meta: "Show #529502 · Item #41068075"
    },
    blackbox: {
      cls: "blackbox",
      html: "<strong>5. Server-Side Black Box:</strong> <em>Trivia for Kids</em> has no <code>ads.txt</code> (HTTP 404); ads sell under <code>libsyn.com/ads.txt</code>. Verified in <code>sellers.json</code>: AdsWizz (#410), Triton (#119273), SoundStack, Spotify, plus resellers Magnite, Equativ, SmartyAds, Nexxen, Audion, Entravision, and Tredio. The winning buyer/DSP stays inside Libsyn’s servers.",
      meta: "Only Libsyn / SSP logs hold buyer"
    },
    delivered: {
      cls: "crimson",
      html: "<strong>6. Single Stitched MP3 Delivered:</strong> Libsyn re-encodes and splices ~8 minutes of auctioned audio directly into the episode file. Parents and Apple Podcasts see one ordinary MP3—with no way to trace which advertiser or buyer won.",
      meta: "76.9–78.1 MB (private cache)"
    }
  };

  function buildPodcastChainSVG() {
    return `<svg id="svg-podcast-chain" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 434" width="1020" height="434" role="img" aria-label="Ad request chain for Trivia for Kids showing visible redirect hops, server-side auction black box, and stitched MP3 output">
  <defs>
    <marker id="arr-ink" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#8a847b"/>
    </marker>
    <marker id="arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#b3242a"/>
    </marker>
  </defs>
  <rect x="0" y="0" width="1020" height="434" fill="#ffffff"/>

  <!-- Zone Headers -->
  <text x="20" y="28" font-family='${F_SANS}' font-size="11" font-weight="700" letter-spacing="1.4" fill="#6e6961">1. VISIBLE ON THE WIRE</text>
  <text x="462" y="28" font-family='${F_SANS}' font-size="11" font-weight="700" letter-spacing="1.4" fill="#171715">2. SERVER-SIDE AUCTION (BLACK BOX)</text>
  <text x="832" y="28" font-family='${F_SANS}' font-size="11" font-weight="700" letter-spacing="1.4" fill="#b3242a">3. DELIVERED</text>

  <!-- Step 1: Listener -->
  <g class="svg-node" data-node="listener">
    <rect class="node-box" x="20" y="44" width="390" height="68" rx="6" fill="#faf9f7" stroke="#d4cec3" stroke-width="1.2"/>
    <text x="36" y="69" font-family='${F_SANS}' font-size="13.5" font-weight="600" fill="#171715">Listener presses Play</text>
    <text x="36" y="88" font-family='${F_SANS}' font-size="12" fill="#5e5952">Sends IP address &amp; app string only</text>
    <rect x="292" y="55" width="104" height="22" rx="3" fill="#f9eeee" stroke="#e2b8ba" stroke-width="1"/>
    <text x="344" y="70" font-family='${F_SANS}' font-size="10.5" font-weight="600" fill="#b3242a" text-anchor="middle">No child flag</text>
  </g>
  <line x1="215" y1="112" x2="215" y2="128" stroke="#8a847b" stroke-width="1.3" marker-end="url(#arr-ink)"/>

  <!-- Step 2: Podtrac -->
  <g class="svg-node" data-node="podtrac">
    <rect class="node-box" x="20" y="132" width="390" height="68" rx="6" fill="#ffffff" stroke="#d4cec3" stroke-width="1.2"/>
    <text x="36" y="157" font-family='${F_SANS}' font-size="13.5" font-weight="600" fill="#171715">Podtrac <tspan dx="6" font-family='${F_MONO}' font-size="11" font-weight="400" fill="#8a847b">dts.podtrac.com</tspan></text>
    <text x="36" y="176" font-family='${F_SANS}' font-size="12" fill="#5e5952">Third-party download counter · redirects request</text>
  </g>
  <line x1="215" y1="200" x2="215" y2="216" stroke="#8a847b" stroke-width="1.3" marker-end="url(#arr-ink)"/>

  <!-- Step 3: Magellan AI -->
  <g class="svg-node" data-node="magellan">
    <rect class="node-box" x="20" y="220" width="390" height="68" rx="6" fill="#ffffff" stroke="#d4cec3" stroke-width="1.2"/>
    <text x="36" y="245" font-family='${F_SANS}' font-size="13.5" font-weight="600" fill="#171715">Magellan AI <tspan dx="6" font-family='${F_MONO}' font-size="11" font-weight="400" fill="#8a847b">mgln.ai/e/1393</tspan></text>
    <text x="36" y="264" font-family='${F_SANS}' font-size="12" fill="#5e5952">Ad attribution · <tspan font-weight="600" fill="#b3242a">sets 60-day tracking cookie</tspan></text>
  </g>
  <line x1="215" y1="288" x2="215" y2="304" stroke="#8a847b" stroke-width="1.3" marker-end="url(#arr-ink)"/>

  <!-- Step 4: Libsyn -->
  <g class="svg-node" data-node="libsyn">
    <rect class="node-box" x="20" y="308" width="390" height="68" rx="6" fill="#ffffff" stroke="#171715" stroke-width="1.4"/>
    <text x="36" y="333" font-family='${F_SANS}' font-size="13.5" font-weight="600" fill="#171715">Libsyn <tspan dx="6" font-family='${F_MONO}' font-size="11" font-weight="400" fill="#8a847b">delivery-edge.libsyn.com</tspan></text>
    <text x="36" y="352" font-family='${F_SANS}' font-size="12" fill="#5e5952">Host &amp; ad stitcher · opens 16 ad slots on this episode</text>
  </g>

  <!-- Elbow arrow from Libsyn into Black Box -->
  <polyline points="410,342 436,342 436,210 458,210" fill="none" stroke="#171715" stroke-width="1.5" marker-end="url(#arr-ink)"/>

  <!-- Zone 2: Server-Side Black Box -->
  <g class="svg-node" data-node="blackbox">
    <rect class="node-box" x="462" y="44" width="332" height="332" rx="7" fill="#151513" stroke="#151513" stroke-width="1.5"/>
    <text x="486" y="75" font-family='${F_SANS}' font-size="10.5" font-weight="700" letter-spacing="1.4" fill="#9c968d">HIDDEN INSIDE LIBSYN’S SERVERS</text>
    <text x="486" y="101" font-family='${F_SERIF}' font-size="19.5" fill="#ffffff">Real-time audio auction</text>
    <text x="486" y="123" font-family='${F_SANS}' font-size="12" fill="#c7c2b9">No parent, app, or auditor can see who won.</text>
    <text x="486" y="139" font-family='${F_SANS}' font-size="12" fill="#c7c2b9">Public registries show who is authorized to bid:</text>

    <line x1="486" y1="157" x2="770" y2="157" stroke="#302e2a" stroke-width="1"/>

    <text x="486" y="179" font-family='${F_SANS}' font-size="10" font-weight="700" letter-spacing="1.3" fill="#9c968d">PRIMARY AUDIO EXCHANGES (VERIFIED)</text>
    <text x="486" y="199" font-family='${F_SANS}' font-size="12.5" font-weight="600" fill="#ffffff">AdsWizz (SiriusXM) · Triton Digital (iHeart)</text>
    <text x="486" y="217" font-family='${F_SANS}' font-size="12" fill="#d8d3ca">SoundStack · Spotify Audience Network</text>

    <text x="486" y="246" font-family='${F_SANS}' font-size="10" font-weight="700" letter-spacing="1.3" fill="#9c968d">AUTHORIZED RESELLERS (LIBSYN ADS.TXT)</text>
    <text x="486" y="266" font-family='${F_SANS}' font-size="12" fill="#d8d3ca">Magnite · Equativ · SmartyAds · Nexxen</text>
    <text x="486" y="283" font-family='${F_SANS}' font-size="12" fill="#d8d3ca">Audion · Entravision · StreamGuys · Tredio</text>

    <line x1="486" y1="302" x2="770" y2="302" stroke="#302e2a" stroke-width="1"/>

    <text x="486" y="324" font-family='${F_SANS}' font-size="10" font-weight="700" letter-spacing="1.3" fill="#e5888c">WINNING BUYER / DSP (CHUMBA, APR. 30)</text>
    <text x="486" y="346" font-family='${F_SANS}' font-size="13" font-weight="600" fill="#ffffff">Hidden — only in Libsyn &amp; exchange logs</text>
  </g>

  <!-- Arrow from Black Box to Delivered MP3 -->
  <line x1="794" y1="210" x2="828" y2="210" stroke="#b3242a" stroke-width="1.6" marker-end="url(#arr-red)"/>

  <!-- Zone 3: Delivered Stitched MP3 -->
  <g class="svg-node" data-node="delivered">
    <rect class="node-box" x="832" y="114" width="168" height="192" rx="7" fill="#f9eeee" stroke="#b3242a" stroke-width="1.5"/>
    <text x="848" y="143" font-family='${F_SANS}' font-size="10.5" font-weight="700" letter-spacing="1.2" fill="#b3242a">STITCHED MP3</text>
    <text x="848" y="170" font-family='${F_SERIF}' font-size="20" fill="#171715">+8 min of ads</text>
    <text x="848" y="191" font-family='${F_SANS}' font-size="12" fill="#32302d">Fused seamlessly into</text>
    <text x="848" y="207" font-family='${F_SANS}' font-size="12" fill="#32302d">one episode file</text>
    <line x1="848" y1="224" x2="984" y2="224" stroke="#e2b8ba" stroke-width="1"/>
    <text x="848" y="244" font-family='${F_SANS}' font-size="11.5" font-weight="600" fill="#171715">Apr. 30: Chumba</text>
    <text x="848" y="264" font-family='${F_SANS}' font-size="11.5" font-weight="600" fill="#b3242a">Dec. 17: GLP-1 drug</text>
    <text x="848" y="280" font-family='${F_SANS}' font-size="11.5" font-weight="600" fill="#b3242a">&amp; $200K loan</text>
  </g>

  <!-- Subtle bottom source line -->
  <text x="20" y="414" font-family='${F_SANS}' font-size="11" fill="#8a847b">Note: On Apple Podcasts, the RSS feed also passes through Podroll (rss.pdrl.fm). Verified Dec. 17, 2026 via live capture, libsyn.com/ads.txt, and ad-exchange sellers.json registries.</text>
</svg>`;
  }

  /* -------------------------------------------------------------
   * GRAPHIC 3: MOBILE APP AD-REQUEST CHAIN SVG (660 x 516)
   * ----------------------------------------------------------- */
  const APP_CASES = [
    {
      slug: "subway_surfers_spinquest",
      figTitle: "Subway Surfers → SpinQuest (18+ Sweepstakes Casino)",
      figSub: "Google Play ‘Everyone 10+’ · Captured live on device · KidAdLens",
      img: "img/spinquest_subway_surfers.jpg",
      imgAlt: "Captured SpinQuest sweepstakes casino ad inside Subway Surfers",
      caption: "<strong>Actual ad captured in Subway Surfers</strong> (Google Play <em>Everyone 10+</em>). Sold for <strong>$1.01 per 1,000 views</strong> via Unity Ads and Kayzen DSP.",
      steps: [
        { kicker: "1. CHILD-RATED APP", title: "Subway Surfers", sub: "Google Play ‘Everyone 10+’ · Android · Publisher: SYBO Games", tone: "paper" },
        { kicker: "2. SAFETY SWITCH FAILURE", title: "Unity LevelPlay Mediation", sub: "App sent kids’ safety flag OFF; mediation labeled the session adult", tone: "crimson" },
        { kicker: "3. AD EXCHANGE (VERIFIED DIRECT)", title: "Unity Ads", sub: "Verified DIRECT seller ‘SYBO’ in unity3d.com/sellers.json (#1092369)", tone: "paper" },
        { kicker: "4. WINNING AD BUYER (DSP) — VISIBLE", title: "Kayzen (kayzen.io)", sub: "Named ad buyer observed directly on device network traffic", tone: "green" },
        { kicker: "5. WINNING PRICE & DELIVERED AD", title: "$1.01 CPM  →  SpinQuest", sub: "18+ Sweepstakes Casino rendered directly inside Subway Surfers", tone: "obsidian" }
      ]
    },
    {
      slug: "blockout_crowncoins",
      figTitle: "Block Out! (4+) → Crown Coins Casino (18+ Sweepstakes Casino)",
      figSub: "Apple App Store ‘4+’ · 19 verified Crown Coins cards across kids’ apps · KidAdLens",
      img: "img/crowncoins_blockout.jpg",
      imgAlt: "Captured Crown Coins Casino sweepstakes ad inside Block Out 4+ puzzle app",
      caption: "<strong>Actual ad captured in Block Out! - Color Sort Puzzle</strong> (Apple App Store <em>4+</em>). Sold for <strong>$45.70 per 1,000 views</strong> via AppLovin Exchange and Moloco DSP (seat #111434).",
      steps: [
        { kicker: "1. CHILD-RATED APP", title: "Block Out! - Color Sort Puzzle", sub: "Apple App Store ‘4+’ · iOS · Publisher: Grand Games (grand.gs)", tone: "paper" },
        { kicker: "2. SAFETY SWITCH FAILURE", title: "AppLovin MAX SDK v13", sub: "AppLovin v13 removed its COPPA child-flag switch; auction ran with zero age check", tone: "crimson" },
        { kicker: "3. AD EXCHANGE (VERIFIED DIRECT)", title: "AppLovin Exchange", sub: "Verified DIRECT seller in applovin.com/sellers.json (Grand Games A.S.)", tone: "paper" },
        { kicker: "4. WINNING AD BUYER (DSP) — VISIBLE", title: "Moloco DSP (moloco.com · seat #111434)", sub: "U.S. demand-side buyer funding 43% of all verified KidAdLens harmful ads", tone: "green" },
        { kicker: "5. WINNING PRICE & DELIVERED AD", title: "$45.70 CPM  →  Crown Coins Casino", sub: "18+ Sweepstakes Casino (crowncoinscasino.com) — direct peer to Chumba Casino", tone: "obsidian" }
      ]
    },
    {
      slug: "artworkout_novig",
      figTitle: "ArtWorkout (4+) → Novig (21+ Sweepstakes Sportsbook)",
      figSub: "Apple App Store ‘4+’ drawing app · Includes third-party reseller cas.ai · KidAdLens",
      img: "img/novig_artworkout.jpg",
      imgAlt: "Captured Novig 21+ sportsbook ad inside ArtWorkout 4+ kids drawing app",
      caption: "<strong>Actual ad captured in ArtWorkout: Learn How to Draw</strong> (Apple <em>4+</em>). Routed through reseller <strong>cas.ai</strong> and <strong>AppLovin Exchange</strong> to <strong>Moloco DSP</strong> at <strong>$19.39 CPM</strong>.",
      steps: [
        { kicker: "1. CHILD-RATED APP", title: "ArtWorkout: Learn How to Draw", sub: "Apple App Store ‘4+’ · iOS · Publisher: MomWillBeProud (artworkout.app)", tone: "paper" },
        { kicker: "2. SAFETY SWITCH FAILURE", title: "AppLovin MAX SDK v13", sub: "Child-flag switch removed in SDK v13; no App Store age-rating check enforced", tone: "crimson" },
        { kicker: "3. THIRD-PARTY RESELLER & EXCHANGE", title: "PSV Clever Ads Solutions (cas.ai) → AppLovin Exchange", sub: "Intermediary monetization wrapper verified in AppLovin sellers.json", tone: "paper" },
        { kicker: "4. WINNING AD BUYER (DSP) — VISIBLE", title: "Moloco DSP (moloco.com · seat #111434)", sub: "Named U.S. buyer winning the 4+ drawing app auction via open bidding", tone: "green" },
        { kicker: "5. WINNING PRICE & DELIVERED AD", title: "$19.39 CPM  →  Novig", sub: "21+ Sweepstakes Sportsbook (novig.us) rendered inside a 4+ drawing app", tone: "obsidian" }
      ]
    }
  ];

  function buildAppChainSVG(c) {
    const styles = {
      paper:    { fill: "#ffffff", stroke: "#d4cec3", sw: "1.2", k: "#6e6961", t: "#171715", s: "#5e5952" },
      crimson:  { fill: "#f9eeee", stroke: "#b3242a", sw: "1.5", k: "#b3242a", t: "#171715", s: "#4a2426" },
      green:    { fill: "#edf4ef", stroke: "#1f5c3f", sw: "1.5", k: "#1f5c3f", t: "#171715", s: "#284436" },
      obsidian: { fill: "#151513", stroke: "#151513", sw: "1.5", k: "#e5888c", t: "#ffffff", s: "#c7c2b9" }
    };
    let body = "";
    c.steps.forEach((st, i) => {
      const y = 20 + i * 98;
      const sty = styles[st.tone];
      body += `
  <rect x="20" y="${y}" width="602" height="74" rx="6" fill="${sty.fill}" stroke="${sty.stroke}" stroke-width="${sty.sw}"/>
  <text x="38" y="${y + 22}" font-family='${F_SANS}' font-size="10" font-weight="700" letter-spacing="1.2" fill="${sty.k}">${esc(st.kicker)}</text>
  <text x="38" y="${y + 44}" font-family='${st.tone === "obsidian" ? F_SERIF : F_SANS}' font-size="${st.tone === "obsidian" ? "17" : "14.5"}" font-weight="${st.tone === "obsidian" ? "400" : "600"}" fill="${sty.t}">${esc(st.title)}</text>
  <text x="38" y="${y + 62}" font-family='${F_SANS}' font-size="12" fill="${sty.s}">${esc(st.sub)}</text>`;
      if (i < c.steps.length - 1) {
        const ay1 = y + 74, ay2 = y + 94;
        body += `\n  <line x1="321" y1="${ay1}" x2="321" y2="${ay2}" stroke="${st.tone === "crimson" ? "#b3242a" : "#8a847b"}" stroke-width="1.4" marker-end="url(#arr-app)"/>`;
      }
    });

    return `<svg id="svg-app-chain" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 516" width="660" height="516" role="img" aria-label="${esc(c.figTitle)}">
  <defs>
    <marker id="arr-app" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#8a847b"/>
    </marker>
  </defs>
  <rect x="0" y="0" width="660" height="516" fill="#ffffff"/>
  ${body}
  <!-- Subtle right visibility bracket -->
  <line x1="636" y1="24" x2="636" y2="482" stroke="#1f5c3f" stroke-width="1.5" stroke-dasharray="3,3"/>
  <text x="647" y="253" font-family='${F_SANS}' font-size="10" font-weight="700" letter-spacing="1.4" fill="#1f5c3f" text-anchor="middle" transform="rotate(90 647 253)">ALL 5 HOPS VISIBLE ON WIRE</text>
</svg>`;
  }

  /* -------------------------------------------------------------
   * MOUNT & INTERACTIVITY
   * ----------------------------------------------------------- */
  document.getElementById("mount-timeline").innerHTML = buildTimelineSVG();
  document.getElementById("mount-podcast-chain").innerHTML = buildPodcastChainSVG();

  // Podcast node inspector
  const inspector = document.getElementById("podcast-inspector");
  document.querySelectorAll("#svg-podcast-chain .svg-node").forEach((g) => {
    g.addEventListener("click", () => {
      document.querySelectorAll("#svg-podcast-chain .svg-node").forEach((n) => n.classList.remove("active"));
      g.classList.add("active");
      const info = PODCAST_NOTES[g.dataset.node];
      if (!info) return;
      inspector.className = "inspector" + (info.cls ? " " + info.cls : "");
      inspector.innerHTML = `<span>${info.html}</span><span class="meta-tag">${esc(info.meta)}</span>`;
    });
  });

  // Mobile app tabs
  let currentCaseIdx = 0;
  function renderCase(idx) {
    currentCaseIdx = idx;
    const c = APP_CASES[idx];
    document.getElementById("mount-app-chain").innerHTML = buildAppChainSVG(c);
    document.getElementById("app-fig-title").textContent = c.figTitle;
    document.getElementById("app-fig-sub").textContent = c.figSub;
    const img = document.getElementById("app-creative-img");
    img.src = c.img;
    img.alt = c.imgAlt;
    document.getElementById("app-creative-cap").innerHTML = c.caption;
    document.querySelectorAll(".case-tab").forEach((b, i) => b.setAttribute("aria-selected", i === idx ? "true" : "false"));
  }
  renderCase(0);
  document.querySelectorAll(".case-tab").forEach((b) => {
    b.addEventListener("click", () => renderCase(Number(b.dataset.case)));
  });

  /* -------------------------------------------------------------
   * MINIMAL AUDIO PLAYERS
   * ----------------------------------------------------------- */
  let activeAudio = null;
  let activeCard = null;
  const PLAY_ICON = '<svg width="12" height="14" viewBox="0 0 12 14" fill="currentColor"><polygon points="2,1 12,7 2,13"/></svg>';
  const PAUSE_ICON = '<svg width="12" height="14" viewBox="0 0 12 14" fill="currentColor"><rect x="2" y="1" width="3" height="12"/><rect x="7" y="1" width="3" height="12"/></svg>';

  function fmt(s) {
    if (!isFinite(s)) return "0:00";
    const m = Math.floor(s / 60);
    const sec = Math.floor(s % 60);
    return m + ":" + (sec < 10 ? "0" : "") + sec;
  }

  document.querySelectorAll(".audio-card").forEach((card) => {
    const audio = new Audio(card.dataset.audio);
    audio.preload = "metadata";
    const btn = card.querySelector(".play-btn");
    const bar = card.querySelector(".audio-bar");
    const fill = card.querySelector(".audio-fill");
    const timeEl = card.querySelector(".audio-time");

    audio.addEventListener("loadedmetadata", () => {
      timeEl.textContent = "0:00 / " + fmt(audio.duration);
    });
    audio.addEventListener("timeupdate", () => {
      const pct = audio.duration ? (audio.currentTime / audio.duration) * 100 : 0;
      fill.style.width = pct + "%";
      timeEl.textContent = fmt(audio.currentTime) + " / " + fmt(audio.duration);
    });
    audio.addEventListener("ended", () => {
      btn.innerHTML = PLAY_ICON;
      fill.style.width = "0%";
      activeAudio = null;
      activeCard = null;
    });
    btn.addEventListener("click", () => {
      if (activeAudio && activeAudio !== audio) {
        activeAudio.pause();
        if (activeCard) activeCard.querySelector(".play-btn").innerHTML = PLAY_ICON;
      }
      if (audio.paused) {
        audio.play();
        btn.innerHTML = PAUSE_ICON;
        activeAudio = audio;
        activeCard = card;
      } else {
        audio.pause();
        btn.innerHTML = PLAY_ICON;
      }
    });
    bar.addEventListener("click", (e) => {
      if (!audio.duration) return;
      const rect = bar.getBoundingClientRect();
      audio.currentTime = Math.max(0, Math.min(1, (e.clientX - rect.left) / rect.width)) * audio.duration;
    });
  });

  /* -------------------------------------------------------------
   * CLEAN SVG & 2x RETINA PNG EXPORTS (ILLUSTRATOR-READY)
   * ----------------------------------------------------------- */
  function serializeSVG(svgEl) {
    const clone = svgEl.cloneNode(true);
    clone.setAttribute("xmlns", "http://www.w3.org/2000/svg");
    clone.querySelectorAll(".active").forEach((el) => el.classList.remove("active"));
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + new XMLSerializer().serializeToString(clone);
  }

  function triggerDownload(blob, filename) {
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1500);
  }

  function resolveFilename(base, id) {
    if (id === "svg-app-chain") {
      const slug = APP_CASES[currentCaseIdx].slug;
      return base.replace("kids_app_ad_chain", "kids_app_" + slug);
    }
    return base;
  }

  document.querySelectorAll("[data-export-svg]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.dataset.exportSvg;
      const svg = document.getElementById(id);
      if (!svg) return;
      const src = serializeSVG(svg);
      triggerDownload(new Blob([src], { type: "image/svg+xml;charset=utf-8" }), resolveFilename(btn.dataset.filename, id));
    });
  });

  document.querySelectorAll("[data-export-png]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.dataset.exportPng;
      const svg = document.getElementById(id);
      if (!svg) return;
      const vb = svg.viewBox.baseVal;
      const w = vb && vb.width ? vb.width : Number(svg.getAttribute("width")) || 1020;
      const h = vb && vb.height ? vb.height : Number(svg.getAttribute("height")) || 440;
      const scale = 2;
      const src = serializeSVG(svg);
      const img = new Image();
      const url = URL.createObjectURL(new Blob([src], { type: "image/svg+xml;charset=utf-8" }));
      img.onload = () => {
        const canvas = document.createElement("canvas");
        canvas.width = w * scale;
        canvas.height = h * scale;
        const ctx = canvas.getContext("2d");
        ctx.fillStyle = "#ffffff";
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
        URL.revokeObjectURL(url);
        canvas.toBlob((blob) => {
          if (blob) triggerDownload(blob, resolveFilename(btn.dataset.filename, id));
        }, "image/png");
      };
      img.src = url;
    });
  });
})();
