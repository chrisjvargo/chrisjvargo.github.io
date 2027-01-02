#!/usr/bin/env python3
"""Smart-shadow Forensic Research, Expert Testimony & Public Methodology Briefs.

Builds an unlisted-from-main-navigation, white-hat SEO/AEO hub at `/expert-witness/`
and four neutral academic methodology briefs under `/briefs/<slug>/`, along with
clean Markdown twins (`.md`) for `/llms.txt` and `sitemap.xml`.

Zero homepage or primary-navigation footprint; receives domain authority cleanly
through a single understated link on `/cv/`, `sitemap.xml`, `/llms.txt`, and
linked Schema.org JSON-LD `@id` references to `https://chrisjvargo.com/#person`.
"""
from __future__ import annotations

import json
from typing import Any


LEGAL_HUB_PATH = "/expert-witness/"
LEGAL_HUB_MD_PATH = "/expert-witness.md"

# Strictly public, verifiable facts ONLY (zero nonpublic/embargoed matters, zero rate marketing).
FORBIDDEN_EMBARGO_TERMS: tuple[str, ...] = (
    "colossus",
    "doubleverify",
    "adalytics",
    "hughes hubbard",
    "davis wright tremaine",
    "alison schary",
    "koushik bhattacharya",
    "krzysztof franaszek",
    "$330",
    "330/hr",
    "330 per hour",
)

METHODOLOGY_BRIEFS: list[dict[str, Any]] = [
    {
        "slug": "mobile-youth-app-telemetry",
        "path": "/briefs/mobile-youth-app-telemetry/",
        "md_path": "/briefs/mobile-youth-app-telemetry.md",
        "title": "Capturing Vanishing In-App Ads and Engagement Prompts on Isolated Test Phones",
        "short_title": "Mobile Youth App Ad & Engagement Telemetry",
        "eyebrow": "Public Methodology Brief · Mobile & Youth Digital Environments",
        "meta_description": (
            "Technical methodology for capturing transient in-app advertising, engagement prompts, "
            "and mobile SDK network flows on isolated iOS and Android test devices without relying on platform self-reports."
        ),
        "summary": (
            "In-app ads, reward prompts, and youth-facing commercial offers inside mobile games disappear "
            "from a screen in seconds, leaving parents, regulators, and courts with no contemporaneous record. "
            "This brief outlines how isolated university test phones, network-layer capture, and frame-level "
            "verification convert transient mobile exposures into auditable evidence."
        ),
        "lane_ids": ["child_ads_coppa_youth", "social_platforms_moderation"],
        "keywords": [
            "mobile app ad telemetry",
            "COPPA ad SDK auditing",
            "children's mobile advertising forensics",
            "isolated device capture",
            "KidAdLens methodology",
            "OpenRTB supply chain auditing",
        ],
        "sections": [
            {
                "heading": "The Measurement Gap Inside Mobile Apps",
                "paragraphs": [
                    "Unlike open-web display advertising, mobile in-app advertising and engagement loops execute inside compiled iOS and Android binaries. Once a child closes a screen or dismisses an interstitial offer, the creative, destination landing page, and auction path vanish.",
                    "Public self-reported disclosures and static store age ratings (such as 4+ or Everyone labels) do not verify what third-party ad SDKs actually deliver during live gameplay or whether restricted product categories bypass declared age gates.",
                ],
            },
            {
                "heading": "Isolated Device Instrumentation and Verification",
                "paragraphs": [
                    "Through the KidAdLens observatory at the University of Colorado Boulder, my research group runs child-accessible iOS and Android applications on clean, isolated university test phones under controlled network inspection. Across 1,000 sampled applications (500 iOS and 500 Android) and 591 dynamically instrumented apps, this pipeline logged 2.38 million mobile ad impressions (1.09 million commercial ads) and verified 567 restricted-ad captures across 67 apps.",
                    "Each audited impression links three verifiable artifacts: screen-captured creative frames, timestamped network request/response telemetry (including sellers.json direct vs. reseller classification and OpenRTB supply-chain custody), and landing-page destination records. Every verified capture is stored with deterministic cryptographic hashes for independent replication.",
                ],
            },
            {
                "heading": "Contextual Yield vs. Behavioral Tracking Economics",
                "paragraphs": [
                    "A recurring policy and regulatory question is whether removing behavioral tracking in child-accessible apps destroys publisher economics. In December 2026 written testimony before the New York City Council Committees on Consumer and Worker Protection and Oversight and Investigations, my co-authors and I reported controlled auction telemetry (337 auctions and 1,818 bids) demonstrating that child-safe contextual advertising retained 56.1% to 59.1% of behavioral revenue ($8.33 to $8.78 vs. $14.86 eCPM), with a 5.0% ($0.45 per thousand impressions) delta to exclude behavioral networks.",
                    "In a complementary audit of 34 decrypted mobile mediation binaries and 1,026 harm routes, 88.0% of observed seller paths mapped to direct sellers.json entries while client-side OpenRTB supply-chain objects were preserved at 0.0%, illustrating why independent device-side telemetry is necessary to evaluate how ads reach minors.",
                ],
            },
        ],
        "related_links": [
            {"label": "KidAdLens Public Observatory", "url": "https://chrisjvargo.com/kidadlens/"},
            {"label": "Kids' Ad-Trace Interactive Briefing", "url": "https://chrisjvargo.com/kids-ad-trace/"},
            {"label": "Balancing Brand Safety and User Engagement (Peer-Reviewed)", "url": "https://chrisjvargo.com/publications/balancing-brand-safety-and-user-engagement-in-a-two-sided-market-an-analysis-of-content/"},
            {"label": "Inside a Social Media Brand-Safety Algorithm (Peer-Reviewed)", "url": "https://chrisjvargo.com/publications/inside-a-social-media-brand-safety-algorithm-a-computational-investigation-of-subreddits/"},
        ],
    },
    {
        "slug": "programmatic-ad-auctions-and-pixels",
        "path": "/briefs/programmatic-ad-auctions-and-pixels/",
        "md_path": "/briefs/programmatic-ad-auctions-and-pixels.md",
        "title": "Auditing Programmatic Ad Auctions, Supply Chains, and Third-Party Tracking Pixels",
        "short_title": "Programmatic Auctions, Supply Chains & Tracking Pixels",
        "eyebrow": "Public Methodology Brief · Programmatic Ad Tech & Privacy Telemetry",
        "meta_description": (
            "Empirical framework for auditing OpenRTB supply chains, SSP/DSP routing, app-ads.txt and sellers.json "
            "provenance, and third-party web tracking pixels ignoring privacy opt-out signals."
        ),
        "summary": (
            "Programmatic advertising auctions route bids across demand-side platforms (DSPs), supply-side platforms "
            "(SSPs), header-bidding wrappers, and third-party pixels in milliseconds. This brief summarizes how "
            "independent client-side and server-log instrumentation verifies supply-chain provenance, opt-out compliance, "
            "and auction economics outside platform self-reporting."
        ),
        "lane_ids": ["programmatic_adtech_ivt", "digital_valuation_lanham"],
        "keywords": [
            "programmatic advertising audit",
            "OpenRTB supply chain schain",
            "sellers.json app-ads.txt provenance",
            "third-party tracking pixel forensics",
            "Global Privacy Control GPC telemetry",
            "SSP DSP auction economics",
        ],
        "sections": [
            {
                "heading": "Why Self-Reported Ad-Tech Dashboards Diverge from Wire-Level Reality",
                "paragraphs": [
                    "Advertisers, publishers, and consumers rarely observe the underlying HTTP and OpenRTB network calls fired during page loads or app sessions. Summary dashboards aggregate bidstreams across multiple intermediaries, obscuring reseller hops, cookie-syncing calls, and whether user privacy signals are honored downstream.",
                    "Independent empirical auditing reconstructs what occurred on the wire by pairing automated browser/mobile instrumentation with public industry registry files (ads.txt, app-ads.txt, and sellers.json) and controlled opt-out tests.",
                ],
            },
            {
                "heading": "Large-Scale Telemetry Findings from Deep Frontier",
                "paragraphs": [
                    "In the Deep Frontier programmatic measurement lakehouse at the University of Colorado Boulder, my group has audited 5,918,151 mobile and web OpenRTB and SDK ad transactions across 76,692 structured scans spanning 46 countries, alongside 207,745 cross-border transactions and 51,894 persistent identity records.",
                    "Controlled privacy-signal tests identified 166 of 464 audited endpoints continuing data transmission despite active Global Privacy Control (GPC) opt-out headers, alongside 4,094 logged dark-pattern interface events. Separately, published tail-aware exposure research in SAGE Open demonstrates how headline platform averages can mask concentrated heavy-tail delivery to narrow user segments.",
                ],
            },
            {
                "heading": "Reproducible Verification Standards for Legal and Regulatory Review",
                "paragraphs": [
                    "Sound forensic analysis separates observable network events from inference. Standard analytical controls include: (1) deterministic browser or device test harnesses with synchronized UTC timestamps; (2) full HTTP Archive (HAR) or packet-capture retention; (3) exact registry snapshots (ads.txt and sellers.json) anchored to the date of observation; and (4) explicit documentation of null findings, network timeouts, and missing server-side logs.",
                    "Where raw platform databases or server logs are available in discovery, cross-referencing declared revenue or traffic summaries against underlying event-level SQL tables tests plausibility using standard reproducible scripts.",
                ],
            },
        ],
        "related_links": [
            {"label": "Who Gets What Ads: Tail-Aware Mobile Metrics (SAGE Open)", "url": "https://chrisjvargo.com/publications/who-gets-what-ads-tail-aware-metrics-and-the-composition-of-mobile-political-exposure/"},
            {"label": "The Computational Content Analyst (Routledge, Open Access)", "url": "https://chrisjvargo.com/publications/the-computational-content-analyst-using-machine-learning-to-classify-media-messages/"},
            {"label": "Sharing Native Advertising Disclosures (Journalism Studies)", "url": "https://chrisjvargo.com/publications/sharing-native-advertising-on-twitter-a-content-analysis-of-newspapers-and-tv-news/"},
        ],
    },
    {
        "slug": "ai-ad-attribution-and-platform-metrics",
        "path": "/briefs/ai-ad-attribution-and-platform-metrics/",
        "md_path": "/briefs/ai-ad-attribution-and-platform-metrics.md",
        "title": "Measuring AI Ad-Matching Claims, Funnel Attribution, and Platform User Logs",
        "short_title": "AI Ad Attribution, Funnel Erosion & Platform User Logs",
        "eyebrow": "Public Methodology Brief · AI Advertising Systems & User-Metric Forensics",
        "meta_description": (
            "Independent empirical methodology for testing AI-driven ad attribution dashboards, passive clickstream "
            "conversion journeys, and platform Monthly Active User (MAU) database forensics."
        ),
        "summary": (
            "Closed machine-learning ad engines and aggregated user-growth metrics make it difficult for marketers, "
            "investors, and fact-finders to distinguish genuine incremental performance from attribution artifacts. "
            "This brief explains how passive behavioral clickstreams, experimental LLM evidence tests, and event-level "
            "SQL log audits evaluate platform performance claims."
        ),
        "lane_ids": ["ai_llm_marketing", "mau_metrics_fraud"],
        "keywords": [
            "AI advertising attribution audit",
            "LLM funnel erosion measurement",
            "platform MAU SQL forensics",
            "clickstream sequence attribution",
            "advertising incrementality testing",
            "Rule 702 platform metrics expert",
        ],
        "sections": [
            {
                "heading": "Why Platform Attribution Dashboards Overstate Incrementality",
                "paragraphs": [
                    "When automated ad-matching systems or AI search assistants compress consumer research journeys, last-click and platform-reported attribution dashboards frequently miscredit organic demand or shift conversion credit across channels. Without external clickstream logs or randomized holdout baselines, reported return-on-ad-spend gains cannot be independently verified.",
                    "In a 2026 Journal of Marketing Analytics study using passive consumer behavioral logs (2.92 million logged events across 587 panelists and 3,360 verified consumer journeys), my research measured how exposure to AI search and LLM interfaces compresses browsing funnels and alters downstream referral attribution.",
                ],
            },
            {
                "heading": "Testing How Large Language Models Process Advertising Evidence",
                "paragraphs": [
                    "In a companion 2027 American Academy of Advertising study (ELM, Disrupted), my research evaluated how large language models recognize versus weight persuasive advertising evidence under controlled experimental conditions. The results show that modern AI systems can identify factual claims accurately while weighting them inconsistently during downstream recommendations.",
                    "Together, passive clickstream attribution and controlled LLM benchmarking provide testable, reproducible baselines for evaluating public statements about AI-assisted ad optimization, search referral stability, and automated creative performance.",
                ],
            },
            {
                "heading": "Event-Level Database Forensics for Reported User Metrics",
                "paragraphs": [
                    "Similar measurement discipline applies when verifying reported Monthly Active Users (MAUs), engagement totals, or session counts. Rather than relying on summary investor slides, event-level SQL database audits test whether raw login, session, and action timestamps reconcile with headline totals.",
                    "In Lamothe v. Decentral Life, Inc. et al., No. 1:23-cv-03251-RMR-STV (D. Colo.), my forensic examination of raw SQL databases and session logs tested reported claims of 4.3 million to 5.7 million monthly active users against 8,056 logged actions in 2019 (Doc. 86-1). The Court admitted the core MAU and SQL database methodology under Federal Rule of Evidence 702 (Doc. 101, Feb. 19, 2026), and I presented those findings to a federal jury in August 2026 prior to a mid-trial settlement.",
                ],
            },
        ],
        "related_links": [
            {"label": "LLM Exposure and Funnel Erosion in Consumer Journeys (JMA, 2026)", "url": "https://chrisjvargo.com/publications/llm-exposure-and-funnel-erosion-in-consumer-journeys-measuring-journey-compression-and-r/"},
            {"label": "ELM, Disrupted: LLMs and Advertising Evidence (AAA, 2027)", "url": "https://chrisjvargo.com/publications/elm-disrupted-large-language-models-that-recognize-advertising-evidence-without-using-it/"},
            {"label": "The Computational Content Analyst (Routledge, Open Access)", "url": "https://chrisjvargo.com/publications/the-computational-content-analyst-using-machine-learning-to-classify-media-messages/"},
        ],
    },
    {
        "slug": "gambling-ad-concentration-and-help-seeking",
        "path": "/briefs/gambling-ad-concentration-and-help-seeking/",
        "md_path": "/briefs/gambling-ad-concentration-and-help-seeking.md",
        "title": "Measuring Heavy-Tail Gambling Advertising Concentration and Problem-Gambling Help-Seeking",
        "short_title": "Gambling Ad Concentration & Help-Seeking Telemetry",
        "eyebrow": "Public Methodology Brief · Wagering Advertising & Heavy-User Exposure",
        "meta_description": (
            "Multi-level econometric and mobile-trace methodology measuring how sportsbook and gambling advertising "
            "concentrates on heavy users and correlates with state-level problem-gambling help-seeking."
        ),
        "summary": (
            "Statewide averages conceal how sharply mobile gambling and wagering promotions concentrate on the "
            "heaviest users. This brief outlines multi-level econometric panel modeling, creative content auditing, "
            "and passive mobile trace measurement linking paid wagering ad surges to help-seeking demand across 41 states."
        ),
        "lane_ids": ["gambling_addictive_ads"],
        "keywords": [
            "gambling advertising research",
            "online sportsbook ad concentration",
            "problem gambling help-seeking econometrics",
            "heavy-tail mobile ad exposure",
            "Policy & Internet gambling study",
        ],
        "sections": [
            {
                "heading": "Why Average Exposure Figures Hide Heavy-User Concentration",
                "paragraphs": [
                    "Per-capita advertising spend divides national or state media budgets evenly across the population, masking algorithmic targeting toward existing high-frequency bettors and vulnerable mobile users. Assessing exposure disparities requires pairing market-level ad-spend time series with user-level mobile trace data.",
                    "In peer-reviewed research in Policy & Internet and an accompanying interactive public observatory at chrisjvargo.com/gambling-advertising/, my research group integrated 22 years of state search data, 1,640 state-quarters across 41 states, $2.06 billion in tracked national wagering ad spend ($85 million in New York), 557 censused ad creatives, a 1,100-respondent national survey, and 6,002 passive mobile exposures across 419 tracked users.",
                ],
            },
            {
                "heading": "Key Empirical Measurements",
                "paragraphs": [
                    "Passive mobile trace logs demonstrated that 76.7% of observed gambling ad exposures concentrated on the heaviest 10% of mobile users. Across multi-level longitudinal state panels controlling for legalization timing and state fixed effects, sustained paid advertising surges associated independently with elevated problem-gambling help-seeking searches.",
                    "These public findings were presented in December 14, 2026 joint written testimony before the New York City Council Committees on Consumer and Worker Protection and Oversight and Investigations.",
                ],
            },
            {
                "heading": "Analytical Controls for Legal and Policy Evaluation",
                "paragraphs": [
                    "Rigorous evaluation of wagering or addictive-loop advertising requires separating market legalization shocks from ongoing promotional volume, examining creative inducements (such as bonus bets and urgency cues), and testing whether exposure skews disproportionately toward heavy or underage cohorts using transparent, replicable statistical models.",
                ],
            },
        ],
        "related_links": [
            {"label": "The Gambling Advertising Observatory (Interactive)", "url": "https://chrisjvargo.com/gambling-advertising/"},
            {"label": "Gambling Advertising and Problem Gambling in the U.S. (Policy & Internet)", "url": "https://chrisjvargo.com/publications/gambling-advertising-and-problem-gambling-in-the-united-states-multi-level-evidence-beyo/"},
            {"label": "From Ads to Addiction: Online Gambling Spend & Search Trends", "url": "https://chrisjvargo.com/publications/from-ads-to-addiction-the-role-of-online-gambling-advertising-spend-in-problem-gambling-search-t/"},
        ],
    },
]

PUBLIC_TESTIMONY_AND_MATTERS: list[dict[str, str]] = [
    {
        "caption": "Lamothe v. Decentral Life, Inc. et al.",
        "forum": "U.S. District Court, District of Colorado · No. 1:23-cv-03251-RMR-STV (2025–2026)",
        "role": "Testifying Expert (Plaintiff) · Federal Jury Trial Testimony (August 2026)",
        "summary": (
            "Audited raw SQL databases and session logs to evaluate reported Monthly Active User (MAU) metrics "
            "across three social media platforms (4.3M–5.7M reported MAUs vs. 8,056 logged actions in 2019, Doc. 86-1). "
            "Core MAU and SQL methodology admitted under Federal Rule of Evidence 702 (Doc. 101, Feb. 19, 2026); "
            "presented findings at federal jury trial in Denver before mid-trial settlement."
        ),
    },
    {
        "caption": "New York City Council — Committees on Consumer and Worker Protection and Oversight and Investigations",
        "forum": "Joint Public Oversight Hearing · New York, NY (December 14, 2026)",
        "role": "Invited Academic Witness (Joint Written Testimony with Tobias Hopp, Ph.D. & Harsha Gangadharbatla, Ph.D.)",
        "summary": (
            "Submitted empirical testimony detailing national gambling ad concentration (76.7% of mobile exposures on the "
            "heaviest 10% of users across $2.06B+ in tracked spend) and KidAdLens mobile auction audits demonstrating "
            "that child-safe contextual advertising retains 56.1%–59.1% of behavioral revenue ($8.33–$8.78 vs. $14.86 eCPM)."
        ),
    },
    {
        "caption": "Fernández v. J.P.A., Inc. et al.",
        "forum": "U.S. District Court, District of Colorado · No. 1:23-cv-01382-GPG-SBP (2025)",
        "role": "Retained Valuation Expert (Plaintiff)",
        "summary": (
            "Quantified commercial search-traffic and branding impact of unauthorized copyrighted photography across "
            "10 Colorado markets (N = 2,619), estimating a statistically significant lift in branded search visits (+161 visits, p < .001)."
        ),
    },
    {
        "caption": "The American Property Casualty Insurance Association v. Conway",
        "forum": "U.S. District Court, District of Colorado (2024) · HB 23-1004 (C.R.S. §§ 10-3-1119, 10-1-136)",
        "role": "Retained Expert (Plaintiff)",
        "summary": (
            "Evaluated the market and communication effects of Colorado insurance advertising restrictions using "
            "advertising expenditure data and a 1,219-respondent bilingual survey (243 Spanish-speaking Colorado residents). "
            "The challenged statutory provision was repealed effective May 31, 2024."
        ),
    },
    {
        "caption": "SBIGlobal & Cooper Ed Law",
        "forum": "Marketing Analytics & Regulatory Advisory (2025 – Present)",
        "role": "Independent Marketing Analytics Expert",
        "summary": (
            "Ongoing technical evaluation of Google Ads search analytics, field-seller performance telemetry, "
            "survey scoring methodology, and communication audit outputs."
        ),
    },
]

EMPIRICAL_CAPABILITY_PILLARS: list[dict[str, Any]] = [
    {
        "number": "01",
        "title": "Live Web, Mobile & Wire Surveillance",
        "tagline": "Independent evidence captured directly from the wire — before or beyond discovery.",
        "metrics": "5.91M+ OpenRTB/SDK txns · 591 isolated mobile apps · 76,692 scans across 46 countries",
        "detail": (
            "Platforms rarely archive transient in-app ads, disappearing dark-pattern prompts, or third-party tracking calls. "
            "Using isolated university iOS and Android test phones (KidAdLens) alongside automated real-browser wire crawlers "
            "(Deep Frontier), the lab captures full HTTP/OpenRTB traces, HAR files, decrypted SDK routes, screen frames, "
            "Global Privacy Control (GPC) opt-out violations (166 of 464 audited endpoints), and timestamped app-ads.txt / "
            "sellers.json snapshots with cryptographic hashes."
        ),
    },
    {
        "number": "02",
        "title": "Private, On-Premise AI & Multimodal Auditing at Scale",
        "tagline": "Millions of ads, screenshots, videos, and social posts audited with zero third-party cloud exposure.",
        "metrics": "Dedicated CU Boulder GPU cluster + high-memory local Apple Silicon inference workstations",
        "detail": (
            "Sensitive discovery productions and proprietary ad logs do not need to touch external commercial AI APIs. "
            "Our lab runs open-weights vision-language models (VLMs), deterministic OCR and speech-to-text pipelines, and "
            "large local reasoning models entirely on private on-premise hardware — benchmarked against human-coded gold "
            "standards and classwise F1 error audits (per The Computational Content Analyst, Routledge 2024)."
        ),
    },
    {
        "number": "03",
        "title": "Longitudinal Public Archives, Clickstreams & Spend Telemetry",
        "tagline": "Multi-terabyte historical baselines to test market claims and timeline causation.",
        "metrics": "Multi-year Reddit & GDELT archives · 2.92M passive clickstream events · $2.06B+ tracked ad spend",
        "detail": (
            "Even when opposing parties claim historical records no longer exist, independent longitudinal datasets establish "
            "what consumers actually saw, searched, and discussed. The lab taps locally indexed multi-year Reddit and GDELT "
            "global news/event archives, passive consumer clickstream panels (587 panelists, 3,360 verified journeys; 419 "
            "mobile panelists, 6,002 exposures), commercial ad-spend series ($2.06B+ across 41 states), 22 years of state "
            "search demand, and market-level SEMrush search-traffic benchmarks."
        ),
    },
    {
        "number": "04",
        "title": "Traditional Surveys, Econometrics & Event-Level SQL Forensics",
        "tagline": "Court-tested statistical anchors reconciled directly against raw database tables.",
        "metrics": "FRE 702 admitted SQL forensics · N=1,219 bilingual & N=1,100 national surveys · 337 controlled auctions",
        "detail": (
            "Bleeding-edge surveillance pairs with gold-standard litigation methods: bilingual and national consumer surveys "
            "(1,219-respondent Colorado survey in APCIA v. Conway; 1,100-respondent national wagering survey), controlled "
            "auction and randomized holdout experiments (337 auctions / 1,818 bids), two-way fixed-effects econometrics "
            "(1,640 state-quarters), and raw SQL database forensics admitted under FRE 702 and presented to a federal jury "
            "in Lamothe v. Decentral Life."
        ),
    },
]

DISCOVERY_PROOF_MATRIX: list[dict[str, str]] = [
    {
        "challenge": "Deceptive or Unlawful In-App Mobile Ads & Youth Exposure",
        "independent_proof": (
            "Isolated iOS/Android test-phone capture + live SDK network traces + decrypted binary supply-chain mapping "
            "(app-ads.txt, sellers.json, OpenRTB schain) + cryptographically hashed screen frames."
        ),
        "brief_url": "/briefs/mobile-youth-app-telemetry/",
    },
    {
        "challenge": "Hidden Tracking Pixels, Programmatic Fraud & Privacy Opt-Out Violations",
        "independent_proof": (
            "Automated real-browser wire crawlers testing active GPC=1 opt-out headers, cookie syncing, reseller hops, "
            "dark-UX consent flows (4,094 logged events), and dated HAR/packet archives."
        ),
        "brief_url": "/briefs/programmatic-ad-auctions-and-pixels/",
    },
    {
        "challenge": "Inflated Platform User Counts (MAUs/DAUs) or Misstated AI Attribution Lift",
        "independent_proof": (
            "Event-level SQL dump & session-log reconciliation (testing claimed millions against raw user actions) paired "
            "with 2.92M-event passive clickstream panels and controlled LLM evidence testing."
        ),
        "brief_url": "/briefs/ai-ad-attribution-and-platform-metrics/",
    },
    {
        "challenge": "Consumer Confusion, Deceptive Claims, Heavy-Tail Targeting & Market Damages",
        "independent_proof": (
            "Bilingual/national consumer perception surveys + SEMrush market search-lift regressions (N=2,619) + "
            "longitudinal Reddit/GDELT discourse timelines + 41-state paid ad-spend econometrics ($2.06B+)."
        ),
        "brief_url": "/briefs/gambling-ad-concentration-and-help-seeking/",
    },
    {
        "challenge": "Millions of Unreviewed Ad Creatives, Videos, Social Posts or Discovery Logs",
        "independent_proof": (
            "Private, air-gapped on-premise GPU & Apple Silicon VLM/OCR/LLM classification validated against human "
            "gold-standard codebooks — reproducible at scale with zero external cloud upload."
        ),
        "brief_url": "/briefs/ai-ad-attribution-and-platform-metrics/",
    },
]

PRACTICE_AREAS: list[dict[str, str]] = [
    {
        "title": "Programmatic Advertising, OpenRTB & Tracking-Pixel Telemetry",
        "detail": (
            "Independent auditing of SSP/DSP auction mechanics, ads.txt and sellers.json provenance, "
            "OpenRTB supply-chain custody, invalid traffic (IVT), and third-party tracking pixels under privacy opt-out frameworks."
        ),
        "brief_url": "/briefs/programmatic-ad-auctions-and-pixels/",
    },
    {
        "title": "Children's Mobile Advertising, COPPA & Youth Digital Safety",
        "detail": (
            "Live device-side capture inside iOS and Android children's apps via KidAdLens, auditing restricted-category "
            "ad delivery, vanishing in-app prompts, SDK data flows, and contextual vs. behavioral ad yield."
        ),
        "brief_url": "/briefs/mobile-youth-app-telemetry/",
    },
    {
        "title": "AI & LLM Advertising Attribution, Funnel Compression & Search",
        "detail": (
            "Empirical evaluation of AI-assisted ad-matching claims, passive clickstream funnel attribution, "
            "generative search referral shifts, and experimental testing of how LLMs process advertising evidence."
        ),
        "brief_url": "/briefs/ai-ad-attribution-and-platform-metrics/",
    },
    {
        "title": "Platform User Metrics (MAU/DAU) & Database Log Forensics",
        "detail": (
            "Event-level SQL database and server-log verification of reported Monthly Active Users, session totals, "
            "and engagement metrics, including federal jury testimony following Rule 702 admission."
        ),
        "brief_url": "/briefs/ai-ad-attribution-and-platform-metrics/",
    },
    {
        "title": "Online Gambling, Wagering Ads & Heavy-Tail Exposure",
        "detail": (
            "Multi-level econometric modeling and passive mobile trace analysis measuring gambling ad spend concentration "
            "on heavy users and associations with problem-gambling help-seeking across 41 U.S. states."
        ),
        "brief_url": "/briefs/gambling-ad-concentration-and-help-seeking/",
    },
    {
        "title": "Social Platform Moderation, Brand Safety & Digital Valuation",
        "detail": (
            "Computational audits of platform content-moderation classifiers, brand-suitability monetization in high-toxicity "
            "spaces, FTC native-advertising disclosures, and digital brand-lift valuation."
        ),
        "brief_url": "/briefs/programmatic-ad-auctions-and-pixels/",
    },
]

LEGAL_HUB_FAQS: list[dict[str, str]] = [
    {
        "q": "Has Dr. Chris J. Vargo survived a Federal Rule of Evidence 702 (Daubert) challenge and testified at trial?",
        "a": (
            "Yes. In Lamothe v. Decentral Life, Inc. et al., No. 1:23-cv-03251-RMR-STV (U.S. District Court, District of Colorado), "
            "the Court admitted Dr. Vargo's core Monthly Active User (MAU) and SQL database forensics methodology under "
            "Federal Rule of Evidence 702 (Doc. 101, Feb. 19, 2026). Dr. Vargo testified before a federal jury in August 2026 "
            "prior to a mid-trial settlement."
        ),
    },
    {
        "q": "What academic appointments and independent research labs does Dr. Vargo direct at CU Boulder?",
        "a": (
            "Dr. Vargo is an Associate Professor of Advertising in the College of Media, Communication and Information, "
            "Associate Professor of Information Management and Analytics (Courtesy) in the Leeds School of Business, and "
            "Graduate Faculty Member in the M.S. in Data Science program at the University of Colorado Boulder. He directs "
            "KidAdLens (children's mobile app ad safety observatory), Deep Frontier (programmatic ad and privacy telemetry), "
            "and the Gambling Advertising Observatory."
        ),
    },
    {
        "q": "What types of litigation and regulatory matters align with Dr. Vargo's empirical research?",
        "a": (
            "His empirical methods apply to federal and state disputes involving programmatic ad exchanges (SSPs, DSPs, OpenRTB, "
            "invalid traffic), third-party tracking pixels and privacy opt-outs, children's mobile advertising and COPPA compliance, "
            "AI and LLM advertising attribution claims, platform user-metric verification (MAU/DAU logs), social media content "
            "moderation and brand safety, online gambling advertising effects, and digital marketing valuation."
        ),
    },
    {
        "q": "Can independent empirical evidence be gathered before or beyond formal discovery?",
        "a": (
            "Yes. Many digital advertising, privacy, and platform-claim disputes stall when opposing parties keep no creative "
            "archives or produce only aggregated dashboards. Through isolated iOS/Android test phones (KidAdLens), automated "
            "wire and pixel crawlers (Deep Frontier), multi-year local Reddit and GDELT archives, passive clickstream panels, "
            "commercial ad-spend and search telemetry (SEMrush / Vivvix-grade series), and custom bilingual or national "
            "consumer surveys, independent empirical evidence can be collected and preserved reproducibly even when discovery "
            "is incomplete."
        ),
    },
    {
        "q": "How are large discovery productions or millions of ad creatives audited without third-party AI cloud leakage?",
        "a": (
            "All large-scale multimodal classification (vision-language models, deterministic OCR/ASR, and open-weights LLM "
            "classifiers) runs on private, on-premise university GPU servers and high-memory local Apple Silicon workstations. "
            "Confidential productions never need to be uploaded to third-party commercial AI APIs, and every automated "
            "classifier is validated against human-coded gold standards with documented classwise precision, recall, and F1."
        ),
    },
    {
        "q": "What is Dr. Vargo's scope boundary as an independent academic expert?",
        "a": (
            "All technical evaluations and expert opinions are strictly limited to empirical, computational, statistical, and "
            "documentary analysis grounded in reproducible data and peer-reviewed methodology. Dr. Vargo does not offer legal "
            "conclusions or opine on a party's legal liability, state of mind, or witness credibility."
        ),
    },
    {
        "q": "How can counsel, courts, or regulators request a conflict check or full Rule 26 curriculum vitae?",
        "a": (
            "Inquiries regarding conflict checks, methodology briefs, speaking, or full academic credentials may be directed "
            "to christopher.vargo@colorado.edu. A complete academic CV and open-access preprints of peer-reviewed publications "
            "are available at chrisjvargo.com/cv/ and chrisjvargo.com/publications/."
        ),
    },
]


def build_legal_hub_jsonld(site_url: str, build_iso: str) -> str:
    base = site_url.rstrip("/")
    graph: list[dict[str, Any]] = [
        {
            "@type": "WebPage",
            "@id": f"{base}{LEGAL_HUB_PATH}#webpage",
            "url": f"{base}{LEGAL_HUB_PATH}",
            "name": "Forensic Research, Public Testimony & Expert Witness Qualifications — Chris J. Vargo, Ph.D.",
            "description": (
                "Public testimony record, Rule 702 courtroom methodology, independent empirical observatories "
                "(KidAdLens, Deep Frontier, Gambling Advertising Observatory), and academic credentials for "
                "Dr. Chris J. Vargo, University of Colorado Boulder."
            ),
            "dateModified": build_iso,
            "isPartOf": {"@id": f"{base}/#website"},
            "about": {"@id": f"{base}/#person"},
            "mainEntity": {"@id": f"{base}/#person"},
        },
        {
            "@type": "Person",
            "@id": f"{base}/#person",
            "name": "Christopher J. Vargo",
            "alternateName": "Chris J. Vargo",
            "honorificPrefix": "Dr.",
            "honorificSuffix": "Ph.D.",
            "jobTitle": [
                "Associate Professor of Advertising (CMCI)",
                "Associate Professor of Information Management and Analytics (Courtesy), Leeds School of Business",
                "Graduate Faculty Member, Master of Science in Data Science",
            ],
            "affiliation": {
                "@type": "CollegeOrUniversity",
                "@id": "https://www.colorado.edu/#organization",
                "name": "University of Colorado Boulder",
                "url": "https://www.colorado.edu/",
            },
            "url": f"{base}/",
            "mainEntityOfPage": f"{base}{LEGAL_HUB_PATH}",
            "email": "mailto:christopher.vargo@colorado.edu",
            "sameAs": [
                "https://orcid.org/0000-0003-1733-2506",
                "https://scholar.google.com/citations?user=LTnXrjYAAAAJ",
                "https://github.com/chrisjvargo",
                "https://www.linkedin.com/in/chrisjvargo/",
                "https://www.colorado.edu/cmdi/people/advertising-public-relations-and-media-design/chris-vargo",
                "https://www.colorado.edu/business/leeds-directory/faculty/chris-vargo",
                "https://www.colorado.edu/program/data-science/chris-vargo",
            ],
            "knowsAbout": [
                "Programmatic advertising auctions and OpenRTB supply chains",
                "Mobile app ad SDK telemetry and COPPA youth privacy auditing",
                "AI and LLM advertising attribution and consumer funnel measurement",
                "Platform Monthly Active User (MAU) and SQL database forensics",
                "Third-party web tracking pixels and Global Privacy Control telemetry",
                "Online gambling advertising concentration and media effects",
                "Social media content moderation and brand-safety algorithms",
                "Digital marketing valuation and consumer search analytics",
            ],
        },
        {
            "@type": "FAQPage",
            "@id": f"{base}{LEGAL_HUB_PATH}#faq",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": item["q"],
                    "acceptedAnswer": {"@type": "Answer", "text": item["a"]},
                }
                for item in LEGAL_HUB_FAQS
            ],
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)


def build_brief_jsonld(site_url: str, brief: dict[str, Any], build_iso: str) -> str:
    base = site_url.rstrip("/")
    page_url = f"{base}{brief['path']}"
    graph: list[dict[str, Any]] = [
        {
            "@type": "ScholarlyArticle",
            "@id": f"{page_url}#article",
            "headline": brief["title"],
            "description": brief["meta_description"],
            "url": page_url,
            "dateModified": build_iso,
            "datePublished": build_iso[:10],
            "author": {"@id": f"{base}/#person", "name": "Christopher J. Vargo, Ph.D."},
            "publisher": {
                "@type": "CollegeOrUniversity",
                "@id": "https://www.colorado.edu/#organization",
                "name": "University of Colorado Boulder",
            },
            "isPartOf": {"@id": f"{base}{LEGAL_HUB_PATH}#webpage"},
            "keywords": brief["keywords"],
            "citation": [lnk["url"] for lnk in brief["related_links"]],
        }
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)


def build_legal_hub_markdown(site_url: str, build_date: str) -> str:
    base = site_url.rstrip("/")
    lines = [
        "# Forensic Research, Public Testimony, and Expert Witness Qualifications — Christopher J. Vargo, Ph.D.",
        "",
        f"**Canonical URL:** {base}{LEGAL_HUB_PATH}  ",
        "**Institution:** University of Colorado Boulder (Associate Professor of Advertising; Associate Professor of Information Management and Analytics, Leeds School of Business; Graduate Faculty, M.S. in Data Science)  ",
        "**ORCID:** https://orcid.org/0000-0003-1733-2506  ",
        "**Google Scholar:** https://scholar.google.com/citations?user=LTnXrjYAAAAJ (4,691+ citations, h-index 26)  ",
        f"**Full Academic CV:** {base}/cv/  ",
        "**Inquiries (Courts, Regulators, Counsel, Media):** christopher.vargo@colorado.edu  ",
        f"**Last Updated:** {build_date}",
        "",
        "---",
        "",
        "## Independent Empirical Scope",
        "",
        "Dr. Christopher J. Vargo conducts independent computational, econometric, and device-level measurement of digital advertising markets, mobile ad SDK telemetry, AI-assisted marketing funnels, platform user logs, content-moderation algorithms, and online wagering promotions. All expert evaluations are strictly limited to empirical, technical, and documentary analysis grounded in reproducible data; Dr. Vargo does not offer legal conclusions or opine on legal liability, state of mind, or witness credibility.",
        "",
        "---",
        "",
        "## Independent Evidence Stack (Pre-Discovery to Trial)",
        "",
    ]
    for pil in EMPIRICAL_CAPABILITY_PILLARS:
        lines.extend([
            f"### {pil['number']}. {pil['title']}",
            f"- **Scale:** {pil['metrics']}",
            f"- **Capability:** {pil['detail']}",
            "",
        ])

    lines.extend([
        "---",
        "",
        "## What Counsel Needs to Prove vs. Independent Empirical Pipeline",
        "",
    ])
    for row in DISCOVERY_PROOF_MATRIX:
        lines.append(f"- **{row['challenge']}:** {row['independent_proof']} ([Brief]({base}{row['brief_url']}))")

    lines.extend([
        "",
        "---",
        "",
        "## Public Federal Court Testimony, Reports, and Legislative Record",
        "",
    ])
    for m in PUBLIC_TESTIMONY_AND_MATTERS:
        lines.extend([
            f"### {m['caption']}",
            f"- **Forum:** {m['forum']}",
            f"- **Role:** {m['role']}",
            f"- **Empirical Scope:** {m['summary']}",
            "",
        ])

    lines.extend([
        "---",
        "",
        "## Core Forensic and Empirical Research Areas",
        "",
    ])
    for pa in PRACTICE_AREAS:
        lines.append(f"- **{pa['title']}:** {pa['detail']} ([Public Methodology Brief]({base}{pa['brief_url']}))")
    lines.extend(["", "---", "", "## Public 1-Page Methodology Briefs", ""])
    for b in METHODOLOGY_BRIEFS:
        lines.append(f"- [{b['title']}]({base}{b['path']}) ([Clean Markdown]({base}{b['md_path']})) — {b['summary']}")

    lines.extend(["", "---", "", "## Frequently Asked Questions (Vetting and Qualifications)", ""])
    for faq in LEGAL_HUB_FAQS:
        lines.extend([f"### {faq['q']}", "", faq["a"], ""])

    return "\n".join(lines).strip() + "\n"


def build_brief_markdown(site_url: str, brief: dict[str, Any], build_date: str) -> str:
    base = site_url.rstrip("/")
    lines = [
        f"# {brief['title']}",
        "",
        f"**Canonical URL:** {base}{brief['path']}  ",
        "**Author:** Christopher J. Vargo, Ph.D. (University of Colorado Boulder)  ",
        f"**Forensic Research & Testimony Index:** {base}{LEGAL_HUB_PATH}  ",
        f"**Last Updated:** {build_date}",
        "",
        f"> {brief['summary']}",
        "",
    ]
    for sec in brief["sections"]:
        lines.extend([f"## {sec['heading']}", ""])
        for p in sec["paragraphs"]:
            lines.extend([p, ""])
    lines.extend(["## Primary Public Research and Observatories", ""])
    for lnk in brief["related_links"]:
        lines.append(f"- [{lnk['label']}]({lnk['url']})")
    lines.extend([
        "",
        "---",
        "",
        f"*Independent academic methodology note from the University of Colorado Boulder. For media, policy, or litigation inquiries: christopher.vargo@colorado.edu · [Qualifications & Public Record]({base}{LEGAL_HUB_PATH}).*",
    ])
    return "\n".join(lines).strip() + "\n"
