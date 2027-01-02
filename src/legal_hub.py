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
        "title": "Tracking Pixels, CIPA / VPPA & Dark Patterns Audits",
        "tagline": "Independent browser and mobile wire capture showing what actually fires — even after 'Reject All.'",
        "metrics": "5.91M+ ad & pixel wire calls · 166/464 endpoints fired past opt-outs · 4,094 dark-pattern events",
        "detail": (
            "In Meta Pixel, CIPA wiretapping, VPPA video-privacy, and cookie-consent litigation, summary dashboards never "
            "show what transmitted on the wire. Using automated real-browser crawlers (Deep Frontier) and isolated iOS and "
            "Android test phones (KidAdLens), our CU Boulder lab captures live HTTP requests, HAR archives, consent-banner "
            "timing, decrypted mobile SDK traffic, and Global Privacy Control (GPC) opt-out violations across 76,692 scans "
            "in 46 countries — verifiable even before formal discovery."
        ),
    },
    {
        "number": "02",
        "title": "Ad Fraud, Click Fraud, Bot Traffic & Fake User Audits",
        "tagline": "Event-level SQL database forensics and passive clickstreams testing inflated metrics and AI washing.",
        "metrics": "FRE 702 admitted SQL forensics · 2.92M passive clickstream events · 3,360 verified journeys",
        "detail": (
            "Platform dashboards frequently blur bot traffic, invalid clicks, synthetic accounts, and overstated AI "
            "attribution lift. We reconcile headline Monthly Active Users (MAUs), reach, and campaign lift directly against "
            "raw timestamped SQL tables and external passive behavioral logs — including core SQL database forensics "
            "admitted under Federal Rule of Evidence 702 (Daubert) and presented to a federal jury in Lamothe v. Decentral "
            "Life (testing 4.3M–5.7M reported MAUs against 8,056 logged actions)."
        ),
    },
    {
        "number": "03",
        "title": "False Advertising, Lanham Act Surveys & Market Damages",
        "tagline": "Daubert-compliant consumer surveys paired with multi-year public archives and ad-spend econometrics.",
        "metrics": "N=1,219 bilingual & N=1,100 national surveys · SEMrush lift (N=2,619) · $2.06B+ tracked ad spend",
        "detail": (
            "Proving implied falsity, likelihood of confusion, consumer deception, or market injury combines gold-standard "
            "survey research with hard behavioral records. Our lab designs and rebuts consumer perception surveys (including "
            "a 1,219-respondent bilingual survey in APCIA v. Conway), quantifies search-traffic brand lift (SEMrush across "
            "10 markets in Fernández), and taps locally indexed multi-year Reddit and GDELT archives alongside 22 years of "
            "state search demand and 41-state paid ad-spend panels."
        ),
    },
    {
        "number": "04",
        "title": "Social Media Addiction, COPPA & Private On-Premise AI Scale",
        "tagline": "Audit millions of ads, screenshots, videos, and social posts locally — zero third-party cloud upload.",
        "metrics": "591 isolated mobile apps · 2.38M mobile ads · Private CU Boulder GPUs & local Apple Silicon AI",
        "detail": (
            "Manual review cannot inspect millions of disappearing social posts, mobile game ads, fake reviews, or discovery "
            "documents, and confidential productions should never be uploaded to commercial AI clouds. Our lab runs "
            "open-weights vision-language models (VLMs), deterministic OCR/ASR, and audited LLM classifiers strictly on "
            "private on-premise university GPUs and high-memory local workstations — validated against human gold-standard "
            "codebooks with transparent precision, recall, and classwise F1 (The Computational Content Analyst, Routledge 2024)."
        ),
    },
]

DISCOVERY_PROOF_MATRIX: list[dict[str, str]] = [
    {
        "challenge": "False Advertising, Lanham Act Claims & Consumer Confusion (Implied Falsity)",
        "independent_proof": (
            "Daubert-compliant consumer perception and likelihood-of-confusion surveys + survey rebuttals + SEMrush "
            "search-traffic valuation (N=2,619) + multi-year local Reddit and GDELT public-perception timelines."
        ),
        "brief_url": "/briefs/programmatic-ad-auctions-and-pixels/",
    },
    {
        "challenge": "Meta Pixel, CIPA Wiretapping, VPPA & Dark-Pattern Cookie Consent",
        "independent_proof": (
            "Automated real-browser forensic tag audits testing whether tracking pixels fire before consent or ignore "
            "'Reject All' and GPC opt-outs (166 of 464 endpoints audited; 4,094 dark-pattern events) with dated HAR logs."
        ),
        "brief_url": "/briefs/programmatic-ad-auctions-and-pixels/",
    },
    {
        "challenge": "Ad Fraud, Click Fraud, Bot Traffic, AI Washing & Inflated User Metrics (MAUs)",
        "independent_proof": (
            "Raw SQL database and server-log forensics (FRE 702 admitted at federal jury trial) + 2.92M-event passive "
            "clickstream panels testing AI attribution claims + programmatic supply-chain (ads.txt / sellers.json) audits."
        ),
        "brief_url": "/briefs/ai-ad-attribution-and-platform-metrics/",
    },
    {
        "challenge": "Social Media Addiction, Children's Privacy (COPPA) & Gambling Ad Targeting",
        "independent_proof": (
            "Isolated university iOS/Android test phones capturing disappearing in-app ads (591 apps, 2.38M impressions, "
            "567 verified captures) + passive mobile exposure panels proving heavy-tail targeting (76.7% on top 10% of users)."
        ),
        "brief_url": "/briefs/mobile-youth-app-telemetry/",
    },
    {
        "challenge": "Auditing Millions of Ads, Fake Reviews, Videos or Discovery Files Securely",
        "independent_proof": (
            "Private on-premise GPU and local Apple Silicon VLM/OCR/LLM pipelines validated against human-coded gold "
            "standards — transparent under FRE 702 with zero third-party AI cloud upload."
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
        "q": "How do you prove a Meta Pixel, tracking pixel, or dark pattern fired before user consent in CIPA or VPPA cases?",
        "a": (
            "Automated real-browser forensic tag audits load target web properties under controlled clean profiles, test "
            "'Reject All' cookie banners and active Global Privacy Control (GPC) opt-out headers, and record full HTTP "
            "Archive (HAR) traces showing exactly what event parameters and identifiers transmitted before or despite user "
            "opt-outs. In CU Boulder's Deep Frontier telemetry across 76,692 scans, 166 of 464 audited endpoints continued "
            "transmitting tracking signals past active opt-outs alongside 4,094 logged dark-pattern interface events."
        ),
    },
    {
        "q": "How do you prove false advertising, click fraud, bot traffic, or inflated user metrics (MAUs) when discovery is limited?",
        "a": (
            "Independent proof pairs traditional Daubert-compliant consumer perception and likelihood-of-confusion surveys "
            "(for Lanham Act implied falsity and deception) with hard technical records: raw SQL database and server-log "
            "forensics (admitted under FRE 702 at federal jury trial in Lamothe v. Decentral Life), 2.92M passive "
            "clickstream events measuring AI attribution and 'AI washing' claims, isolated iOS/Android test phones for "
            "social media addiction and COPPA ad capture, locally indexed multi-year Reddit and GDELT archives, and "
            "commercial ad-spend and SEMrush search valuation."
        ),
    },
    {
        "q": "How are millions of ad creatives, fake reviews, or discovery documents audited without third-party AI cloud leakage?",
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
                "False advertising and Lanham Act consumer perception surveys",
                "Digital marketing expert witness and social media expert witness testimony",
                "Digital forensics for Meta Pixel, CIPA wiretapping, VPPA, and tracking pixel litigation",
                "Ad fraud, click fraud, bot traffic, and invalid traffic (IVT) auditing",
                "Dark patterns and cookie consent compliance telemetry",
                "Social media addiction, COPPA, and children's mobile app advertising forensics",
                "AI false advertising, AI washing, and automated attribution auditing",
                "Platform Monthly Active User (MAU) SQL database forensics under Rule 702 (Daubert)",
                "Online gambling and sports betting advertising concentration",
                "Likelihood of confusion surveys, survey rebuttals, and digital brand valuation",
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
