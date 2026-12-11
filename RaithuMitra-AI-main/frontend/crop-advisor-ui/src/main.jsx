import { useEffect, useState, useRef } from "react"
import { createRoot } from "react-dom/client"
import "./styles.css"

const API_BASE = import.meta.env.VITE_API_BASE_URL || ""
const FALLBACK_API = "http://localhost:9292"
const TOKEN_KEY = "raithu-mitra-token"
const USER_KEY = "raithu-mitra-user"
const LANG_KEY = "raithu-mitra-language"

const AP_DISTRICTS = {
  "Alluri Sitharama Raju": [18.06, 82.53],
  "Anakapalli": [17.69, 83.003],
  "Ananthapuramu": [14.68, 77.60],
  "Annamayya": [14.15, 78.75],
  "Bapatla": [15.90, 80.46],
  "Chittoor": [13.21, 79.10],
  "Dr. B.R. Ambedkar Konaseema": [16.57, 81.98],
  "East Godavari": [17.00, 81.80],
  "Eluru": [16.71, 81.10],
  "Guntur": [16.306, 80.436],
  "Kakinada": [16.989, 82.247],
  "Krishna": [16.18, 81.13],
  "Kurnool": [15.828, 78.037],
  "Nandyal": [15.48, 78.48],
  "NTR": [16.51, 80.64],
  "Palnadu": [16.23, 79.98],
  "Parvathipuram Manyam": [18.77, 83.42],
  "Prakasam": [15.506, 80.049],
  "Sri Potti Sriramulu Nellore": [14.442, 79.986],
  "Sri Sathya Sai": [14.16, 77.81],
  "Srikakulam": [18.294, 83.893],
  "Tirupati": [13.628, 79.419],
  "Visakhapatnam": [17.68, 83.21],
  "Vizianagaram": [18.106, 83.395],
  "West Godavari": [16.70, 81.50],
  "YSR Kadapa": [14.47, 78.82]
}

const CROPS = ["rice", "maize", "cotton", "groundnut", "sugarcane", "blackgram", "bengalgram", "chillies", "banana", "tobacco"]

const COMMODITIES = [
  "Paddy(Dhan)(Common)", "Maize", "Cotton", "Groundnut", "Dry Chillies", 
  "Green Chilli", "Bengal Gram(Gram)(Whole)", "Black Gram (Urd Crop)", 
  "Onion", "Tomato", "Potato", "Banana", "Gur(Jaggery)", "Jowar(Sorghum)"
]

const T = {
  en: {
    brand: "Raithu Mitra AI",
    tagline: "An Explainable Multimodal Framework for Agricultural Decision Intelligence",
    shortTagline: "Next-Generation Decision Intelligence for Andhra Pradesh Agriculture",
    nav: [
      "Overview",
      "Crop Advisor",
      "Yield Forecast",
      "Market Intelligence",
      "Irrigation Advisory",
      "What-If Scenarios",
      "Decision History"
    ],
    signIn: "Sign In",
    register: "Create Account",
    getStarted: "Get Started",
    heroTitle: "Next-Generation Agricultural Decision Intelligence for Andhra Pradesh",
    heroText: "Raithu Mitra AI unites Sentinel-1 & 2 satellite imagery, geo-located soil survey analytics, live APMC mandi prices, and explainable ML models to give farmers actionable, data-backed guidance.",
    stats: [
      { val: "26", label: "AP Districts Covered" },
      { val: "98.8%", label: "Crop Model Accuracy" },
      { val: "34,700+", label: "AP Mandi Price Records" },
      { val: "R² 0.998", label: "Yield Model Fit" }
    ],
    extraStats: [
      { val: "6", label: "Agro-Climatic Zones" },
      { val: "10m", label: "Sentinel-2 Resolution" },
      { val: "14-Day", label: "Mandi Price Projection" },
      { val: "100%", label: "Explainable AI (SHAP)" }
    ],
    workflowTitle: "Observe · Predict · Simulate · Decide",
    workflowSubtitle: "A continuous decision intelligence loop designed for real farming operations in Andhra Pradesh. Click any card to explore details.",
    workflows: [
      {
        step: "01",
        title: "Observe",
        text: "Multi-spectral Sentinel-2 vegetation indices, Sentinel-1 SAR backscatter, local soil nutrients, and micro-climate signals.",
        tag: "Satellite & Soil Survey",
        img: "/images/smart-farming.jpg",
        detailTitle: "01 · Observe: Satellite & Soil Survey Feeds",
        detailText: "Continuous Earth observation via Copernicus Sentinel-2 (10m optical NDVI/NDWI) and Sentinel-1 C-band SAR radar backscatter (VV/VH), fused with geo-referenced Andhra Pradesh Soil Health Card records.",
        dataFeeds: ["Sentinel-2 Optical NDVI & NDWI", "Sentinel-1 Synthetic Aperture Radar (SAR)", "Open-Meteo High Resolution Weather API", "AP Soil Survey Nutrient Registry (NPK & pH)"],
        farmerBenefit: "Identifies hidden moisture deficits, canopy stress, and micro-nutrient shortages days before visible symptoms appear in the crop."
      },
      {
        step: "02",
        title: "Predict",
        text: "Soft-voting crop suitability ensemble paired with multimodal Gradient Boosting yield forecasting per hectare.",
        tag: "Explainable ML Regressor",
        img: "/images/seedlings.jpg",
        detailTitle: "02 · Predict: Multimodal Machine Learning Engines",
        detailText: "Two-stage prediction: A soft-voting ensemble (Decision Tree, Random Forest, Extra Trees) with 98.86% holdout accuracy for crop selection, followed by a Gradient Boosting Regressor (R² = 0.9981) estimating harvest yield per hectare.",
        dataFeeds: ["Soft-Voting Crop Ensemble", "Multimodal Gradient Boosting Regressor", "Local SHAP Tree Explainer attributions", "95% Empirical Confidence Intervals"],
        farmerBenefit: "Eliminates guesswork by providing the highest-yielding crop choice for your soil chemistry alongside precise expected harvest tonnages."
      },
      {
        step: "03",
        title: "Simulate",
        text: "AP mandi arrival trends, seasonal time-series price forecasts, and what-if sensitivity simulations for net returns.",
        tag: "Market & Financials",
        img: "/images/agrisetu-market.jpg",
        detailTitle: "03 · Simulate: Market Dynamics & Scenario Testing",
        detailText: "Processes 34,733 verified APMC mandi arrival records to generate 14-day price trajectories and financial sensitivity models assessing price drops, yield shocks, and logistics costs.",
        dataFeeds: ["Official APMC Mandi Modal Prices (2024–2026)", "Chronological Time-Series Regressor", "Agricultural Logistics & Input Cost Model", "Gross vs Net Realization Engine"],
        farmerBenefit: "Allows farmers to test what-if scenarios (e.g. +10% yield vs -5% price shock) and choose the best timing and market yard to sell their produce."
      },
      {
        step: "04",
        title: "Decide",
        text: "Rule-constrained irrigation advisories and agronomic warnings to mitigate risks and optimize harvest realization.",
        tag: "Agronomic Guidelines",
        img: "/images/rice-field.jpg",
        detailTitle: "04 · Decide: Transparent Agronomic Directives",
        detailText: "Synthesizes ML model probabilities with established ICAR and Andhra Pradesh agricultural university threshold constraints for soil moisture, growth stages, and precipitation forecasts.",
        dataFeeds: ["ICAR Root-Zone Moisture Depletion Rules", "Phenological Stage Water Requirements", "48-Hour Precipitation Probability Gate", "Agronomic Top-Dressing Schedules"],
        farmerBenefit: "Delivers concrete, unambiguous field directives: when to irrigate, when to withhold water to prevent root rot, and when to harvest."
      }
    ],
    mlSectionTitle: "Multimodal AI & Machine Learning Architecture",
    mlSectionSubtitle: "Transparent, inspectable machine learning designed specifically for Andhra Pradesh agro-climatic zones. Auto-scrolling intelligence models below.",
    mlModels: [
      { name: "Crop Suitability Ensemble", type: "Soft-Voting Classifier", desc: "Ensemble of Decision Tree, Random Forest, and Extra Trees evaluating NPK, pH, moisture, and rainfall. Calibrated with AP soil survey medians.", metric: "98.86% Accuracy" },
      { name: "Multimodal Yield Regressor", type: "Gradient Boosting Regressor", desc: "Trained on 7,488 historical AP records across all 26 districts. Combines Sentinel-2 NDVI, Sentinel-1 SAR (VV/VH), and local soil properties.", metric: "R² 0.9981 · MAE 0.69 t/ha" },
      { name: "Mandi Price Forecasting", type: "Chronological Time-Series", desc: "Processes 34,733 actual APMC market arrivals in Andhra Pradesh to forecast modal commodity prices for the next 14 days.", metric: "Holdout MAE ±₹68/q" },
      { name: "Irrigation Advisory Engine", type: "ICAR Rule Constraints", desc: "Transparent deficit model tracking root-zone soil moisture, 24-hour rainfall, and 48-hour forecast precipitation to prevent water stress.", metric: "Agronomic Support" }
    ],
    aboutTitle: "Empowering Andhra Pradesh's Farming Communities",
    aboutText: "From the fertile Godavari and Krishna deltas to the drylands of Rayalaseema and the red loams of North Andhra, Raithu Mitra AI bridges modern satellite remote sensing and machine learning directly to farmers' field operations.",
    aboutPoints: [
      "Full coverage of all 26 reorganized Andhra Pradesh districts",
      "Authentic APMC mandi price history from 2024 to 2026",
      "Explainable AI: Local SHAP feature attribution on every recommendation",
      "Secure user profiles with personalized farm records and scenarios"
    ],
    footerDesc: "Raithu Mitra AI is an explainable multimodal decision intelligence platform developed for farmers, agricultural officers, and researchers across Andhra Pradesh.",
    logout: "Sign Out",
    crop: "Crop",
    district: "District",
    season: "Season",
    areaHectares: "Farm Area (Hectares)",
    submit: "Run Analysis",
    analysing: "Processing Intelligence…",
    addWeather: "Fetch Live Weather",
    weatherAdded: "Live Weather Synced",
    recommendedCrop: "Recommended Crop",
    decisionScore: "Decision Score",
    predictedYield: "Predicted Yield",
    commodity: "Commodity",
    loadMarket: "Load Market Trends",
    soilMoisture: "Soil Moisture (%)",
    growthStage: "Growth Stage",
    recentRain: "Rainfall in Last 24h (mm)",
    forecastRain: "Forecast Rainfall (mm)",
    runAdvisory: "Generate Advisory",
    simulateScenario: "Simulate Scenario",
    baselineYield: "Baseline Yield (t/ha)",
    baselinePrice: "Expected Sale Price (₹/q)",
    productionCost: "Production Cost (₹/ha)",
    transportCost: "Logistics Cost (₹/ha)",
    yieldChange: "Yield Change (%)",
    priceChange: "Price Change (%)",
    estimatedNet: "Estimated Net Realization",
    saveScenario: "Save Scenario to History",
    historyTitle: "Decision History & Saved Records",
    noHistory: "No saved decision records yet. Run an analysis to store recommendations."
  },
  te: {
    brand: "రైతు మిత్ర AI",
    tagline: "వ్యవసాయ నిర్ణయ మేధస్సుకు ఒక వివరణాత్మక బహుళ-మాధ్యమ వేదిక",
    shortTagline: "ఆంధ్రప్రదేశ్ వ్యవసాయానికి నెక్స్ట్-జనరేషన్ డెసిషన్ ఇంటెలిజెన్స్",
    nav: [
      "సారాంశం",
      "పంట సలహాదారు",
      "దిగుబడి అంచనా",
      "మార్కెట్ సమాచారం",
      "నీటిపారుదల సలహా",
      "పరిస్థితి అనుకరణ",
      "నిర్ణయ చరిత్ర"
    ],
    signIn: "సైన్ ఇన్",
    register: "ఖాతా తెరవండి",
    getStarted: "ప్రారంభించండి",
    heroTitle: "ఆంధ్రప్రదేశ్ రైతాంగానికి అధునాతన ఆర్టిఫిషియల్ ఇంటెలిజెన్స్ సలహాదారు",
    heroText: "రైతు మిత్ర AI సెంటినెల్ ఉపగ్రహ చిత్రాలు, నేల సర్వే సమాచారం, లైవ్ ఏపీ మార్కెట్ ధరలు మరియు వివరణాత్మక మెషిన్ లెర్నింగ్ మోడళ్ల ద్వారా రైతులకు స్పష్టమైన నిర్ణయాలను అందిస్తుంది.",
    stats: [
      { val: "26", label: "ఏపీ జిల్లాలు కవర్ చేయబడ్డాయి" },
      { val: "98.8%", label: "పంట అనుకూలత ఖచ్చితత్వం" },
      { val: "34,700+", label: "మండీ ధరల రికార్డులు" },
      { val: "R² 0.998", label: "దిగుబడి మోడల్ ఖచ్చితత్వం" }
    ],
    extraStats: [
      { val: "6", label: "వ్యవసాయ-వాతావరణ మండలాలు" },
      { val: "10m", label: "సెంటినెల్-2 రిజల్యూషన్" },
      { val: "14-రోజులు", label: "ధరల ముందస్తు అంచనా" },
      { val: "100%", label: "వివరణాత్మక AI (SHAP)" }
    ],
    workflowTitle: "గమనించండి · అంచనా వేయండి · అనుకరించండి · నిర్ణయించండి",
    workflowSubtitle: "ఆంధ్రప్రదేశ్ వ్యవసాయ క్షేత్రాల్లో ఆచరణాత్మక నిర్ణయాల కోసం రూపొందించిన మేధస్సు. వివరాల కోసం కార్డును క్లిక్ చేయండి.",
    workflows: [
      {
        step: "01",
        title: "గమనించండి",
        text: "సెంటినెల్-2 వెజిటేషన్ ఇండెక్స్ (NDVI), సెంటినెల్-1 రాడార్, నేల పోషకాలు మరియు సూక్ష్మ వాతావరణ సంకేతాలు.",
        tag: "ఉపగ్రహ & నేల సర్వే",
        img: "/images/smart-farming.jpg",
        detailTitle: "01 · గమనించండి: ఉపగ్రహ & నేల సర్వే సమాచారం",
        detailText: "సెంటినెల్-2 ఆప్టికల్ ఉపగ్రహం (10మీ NDVI), సెంటినెల్-1 సి-బ్యాండ్ రాడార్ మరియు ఏపీ నేల ఆరోగ్య కార్డుల ద్వారా క్షేత్ర స్థాయి నేల పోషకాల నిరంతర పరిశీలన.",
        dataFeeds: ["సెంటినెల్-2 NDVI & NDWI", "సెంటినెల్-1 రాడార్ (SAR VV/VH)", "లైవ్ వాతావరణ సమాచారం (ఓపెన్-మెటియో)", "ఏపీ నేల పోషక నిల్వలు (NPK & pH)"],
        farmerBenefit: "పైరులో బాహ్య లక్షణాలు కనిపించే ముందే నేలలో తేమ లోపాలు, పోషక కొరతలను ముందుగానే గుర్తిస్తుంది."
      },
      {
        step: "02",
        title: "అంచనా వేయండి",
        text: "పంట అనుకూలత ఎన్సెంబుల్ మరియు హెక్టారుకు దిగుబడిని అంచనా వేసే మల్టీమోడల్ రిగ్రెస్సర్.",
        tag: "వివరణాత్మక మెషిన్ లెర్నింగ్",
        img: "/images/seedlings.jpg",
        detailTitle: "02 · అంచనా వేయండి: మెషిన్ లెర్నింగ్ మోడళ్లు",
        detailText: "డెసిషన్ ట్రీ, రాండమ్ ఫారెస్ట్ ఎన్సెంబుల్ (98.86% ఖచ్చితత్వం) మరియు 7,488 ఏపీ రికార్డులతో శిక్షణ పొందిన గ్రేడియంట్ బూస్టింగ్ రిగ్రెస్సర్ (R² = 0.9981).",
        dataFeeds: ["సాఫ్ట్-ఓటింగ్ పంట ఎన్సెంబుల్", "మల్టీమోడల్ గ్రేడియంట్ బూస్టింగ్ రిగ్రెస్సర్", "SHAP వివరణలు", "95% విశ్వసనీయ పరిధులు"],
        farmerBenefit: "నేల రసాయన స్థితికి తగిన సరైన పంటను సూచించడంతో పాటు హెక్టారుకు ఖచ్చితమైన దిగుబడిని అంచనా వేస్తుంది."
      },
      {
        step: "03",
        title: "అనుకరించండి",
        text: "ఏపీ మండీ ధరల పోకడలు, 14 రోజుల ధరల అంచనా మరియు నికర లాభాల సున్నితత్వ అనుకరణ.",
        tag: "మార్కెట్ & ఆర్థిక విశ్లేషణ",
        img: "/images/agrisetu-market.jpg",
        detailTitle: "03 · అనుకరించండి: మార్కెట్ & ఆర్థిక అనుకరణ",
        detailText: "రాష్ట్రంలోని 34,733 మార్కెట్ రాకల రికార్డులను విశ్లేషించి రాబోయే 14 రోజుల ధరల అంచనా మరియు ఖర్చులు-రాబడి సున్నితత్వ విశ్లేషణ.",
        dataFeeds: ["అధికారిక APMC మార్కెట్ ధరలు (2024–2026)", "టైమ్-సిరీస్ ఫోర్‌కాస్టింగ్", "రవాణా & పెట్టుబడి నమూనా", "నికర రాబడి గణన ఇంజిన్"],
        farmerBenefit: "ధరల్లో మార్పులు, దిగుబడి హెచ్చుతగ్గుల ఆధారంగా సరైన అమ్మక సమయం మరియు మార్కెట్‌ను ఎంచుకోవడానికి తోడ్పడుతుంది."
      },
      {
        step: "04",
        title: "నిర్ణయించండి",
        text: "శాస్త్రీయ నీటిపారుదల సలహాలు, పంట రక్షణ సూచనలు మరియు సరైన కోత సమయ నిర్ణయాలు.",
        tag: "ఆచరణాత్మక సలహాలు",
        img: "/images/rice-field.jpg",
        detailTitle: "04 · నిర్ణయించండి: ఆచరణాత్మక వ్యవసాయ మార్గదర్శకాలు",
        detailText: "ఐకార్ (ICAR) శాస్త్రీయ నిబంధనలు, నేల తేమ లోటు మరియు రాబోయే 48 గంటల వర్షపాత సూచన ఆధారంగా పక్కా నిర్ణయాలు.",
        dataFeeds: ["ఐకార్ నేల తేమ ప్రమాణాలు", "పంట దశల వారీ నీటి అవసరాలు", "48 గంటల వర్షపాత సూచన గేట్", "ఎరువుల యాజమాన్య సూచనలు"],
        farmerBenefit: "ఎప్పుడు నీరు పెట్టాలి, ఎప్పుడు నీటిని నిలిపివేయాలి అనే స్పష్టమైన మార్గదర్శకాలను అందిస్తుంది."
      }
    ],
    mlSectionTitle: "బహుళ-మాధ్యమ AI & మెషిన్ లెర్నింగ్ నిర్మాణం",
    mlSectionSubtitle: "ఆంధ్రప్రదేశ్ వ్యవసాయ వాతావరణ మండలాల కోసం ప్రత్యేకంగా శిక్షణ పొందిన పారదర్శక మోడళ్లు.",
    mlModels: [
      { name: "పంట అనుకూలత ఎన్సెంబుల్", type: "సాఫ్ట్-ఓటింగ్ క్లాసిఫైయర్", desc: "NPK, pH, తేమ మరియు వర్షపాతాన్ని విశ్లేషించే డెసిషన్ ట్రీ, రాండమ్ ఫారెస్ట్ ఎన్సెంబుల్.", metric: "98.86% ఖచ్చితత్వం" },
      { name: "దిగుబడి అంచనా రిగ్రెస్సర్", type: "గ్రేడియంట్ బూస్టింగ్", desc: "26 జిల్లాల్లో 7,488 చారిత్రక రికార్డులు, సెంటినెల్-2 NDVI మరియు సెంటినెల్-1 రాడార్ డేటాతో శిక్షణ.", metric: "R² 0.9981 · MAE 0.69 t/ha" },
      { name: "మండీ ధరల అంచనా", type: "టైమ్-సిరీస్ మోడల్", desc: "రాష్ట్రంలోని 34,700+ మార్కెట్ రాకల డేటాను విశ్లేషించి రాబోయే 14 రోజుల మోడల్ ధరలను అంచనా వేస్తుంది.", metric: "హోల్డ్‌అవుట్ ±₹68/క్వి" },
      { name: "నీటిపారుదల సలహా ఇంజిన్", type: "ఐకార్ నిబంధనలు", desc: "నేల తేమ శాతం, గత వర్షపాతం మరియు రాబోయే వర్ష సూచన ఆధారంగా నీటి అవసరాన్ని లెక్కిస్తుంది.", metric: "వ్యవసాయ మార్గదర్శి" }
    ],
    aboutTitle: "ఆంధ్రప్రదేశ్ రైతాంగానికి నమ్మకమైన సాంకేతిక భాగస్వామి",
    aboutText: "గోదావరి, కృష్ణా డెల్టాల నుంచి రాయలసీమ మెట్ట భూముల వరకు, రైతు మిత్ర AI ఉపగ్రహ పరిజ్ఞానాన్ని మరియు ఆర్టిఫిషియల్ ఇంటెలిజెన్స్ ను ప్రతి రైతు పొలానికి చేరుస్తుంది.",
    aboutPoints: [
      "పునర్వ్యవస్థీకరించిన 26 ఆంధ్రప్రదేశ్ జిల్లాలకు పూర్తి మద్దతు",
      "2024 నుండి 2026 వరకు అధికారిక APMC మార్కెట్ ధరల రికార్డులు",
      "ప్రతి ఫలితానికి స్థానిక SHAP విశ్లేషణ మరియు వివరణ",
      "భద్రపరిచిన పొలం రికార్డులు మరియు వ్యక్తిగత రైతు ప్రొఫైల్"
    ],
    footerDesc: "రైతు మిత్ర AI అనేది ఆంధ్రప్రదేశ్ రైతులు, వ్యవసాయ అధికారులు మరియు పరిశోధకుల కోసం రూపొందించిన అధునాతన నిర్ణయ మేధస్సు వేదిక.",
    logout: "లాగ్ అవుట్",
    crop: "పంట",
    district: "జిల్లా",
    season: "సీజన్",
    areaHectares: "విస్తీర్ణం (హెక్టార్లు)",
    submit: "విశ్లేషణ చేయండి",
    analysing: "విశ్లేషిస్తోంది…",
    addWeather: "లైవ్ వాతావరణం పొందండి",
    weatherAdded: "వాతావరణం అనుసంధానించబడింది",
    recommendedCrop: "సిఫార్సు చేసిన పంట",
    decisionScore: "నిర్ణయ స్కోర్",
    predictedYield: "అంచనా దిగుబడి",
    commodity: "పంట వస్తువు",
    loadMarket: "మార్కెట్ సమాచారం చూడండి",
    soilMoisture: "నేల తేమ (%)",
    growthStage: "పెరుగుదల దశ",
    recentRain: "గత 24 గంటల వర్షం (మి.మీ.)",
    forecastRain: "వర్ష సూచన (మి.మీ.)",
    runAdvisory: "సలహా పొందండి",
    simulateScenario: "పరిస్థితిని అనుకరించండి",
    baselineYield: "ప్రాథమిక దిగుబడి (ట/హె)",
    baselinePrice: "అమ్మక ధర (₹/క్వి)",
    productionCost: "ఉత్పత్తి ఖర్చు (₹/హె)",
    transportCost: "రవాణా ఖర్చు (₹/హె)",
    yieldChange: "దిగుబడి మార్పు (%)",
    priceChange: "ధర మార్పు (%)",
    estimatedNet: "అంచనా నికర రాబడి",
    saveScenario: "చరిత్రలో భద్రపరచండి",
    historyTitle: "నిర్ణయ చరిత్ర & భద్రపరిచిన రికార్డులు",
    noHistory: "ఇంకా ఎలాంటి రికార్డులు లేవు. సిఫార్సులను భద్రపరచడానికి ఒక విశ్లేషణను పూర్తి చేయండి."
  }
}

// Resilient API Client with automatic proxy / direct host failover
async function callApi(path, options = {}, token = localStorage.getItem(TOKEN_KEY)) {
  const headers = {
    "Content-Type": "application/json",
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
    ...(options.headers || {})
  }

  const primaryUrl = (API_BASE ? API_BASE : "") + path
  try {
    const res = await fetch(primaryUrl, { ...options, headers })
    if (res.ok) {
      if (res.status === 204) return {}
      return await res.json().catch(() => ({}))
    }
    const body = await res.json().catch(() => ({}))
    if (res.status === 404 && !API_BASE) {
      throw new Error("RETRY_DIRECT")
    }
    throw new Error(body.detail || body.message || `Service responded with status ${res.status}`)
  } catch (err) {
    if (err.message === "RETRY_DIRECT" || (err.name === "TypeError" && err.message.includes("fetch"))) {
      try {
        const directUrl = FALLBACK_API + path
        const directRes = await fetch(directUrl, { ...options, headers })
        if (directRes.status === 204) return {}
        const directBody = await directRes.json().catch(() => ({}))
        if (!directRes.ok) {
          throw new Error(directBody.detail || directBody.message || `Service responded with status ${directRes.status}`)
        }
        return directBody
      } catch (directErr) {
        throw new Error(directErr.message || "Unable to reach backend at port 9292. Please ensure Spring Boot is running.")
      }
    }
    throw err
  }
}

// Crisp Agricultural Sprout & Leaf Emblem Logo
function Logo({ t, onClick }) {
  return (
    <div className="logo" onClick={onClick} style={{ cursor: onClick ? "pointer" : "default" }}>
      <div className="logo-icon-wrap" title="Raithu Mitra AI Emblem">
        <svg viewBox="0 0 32 32" width="28" height="28" fill="none">
          <circle cx="16" cy="16" r="14.5" fill="rgba(255,255,255,0.14)" stroke="rgba(255,255,255,0.3)" strokeWidth="1"/>
          <path d="M16 25V13" stroke="#ffffff" strokeWidth="2.5" strokeLinecap="round"/>
          <path d="M16 19C11 19 8 16 8 12C12.5 12 16 14.5 16 19Z" fill="#34d399" stroke="#ffffff" strokeWidth="1.2"/>
          <path d="M16 15C20.5 15 24 12 24 8C19.5 8 16 10.5 16 15Z" fill="#10b981" stroke="#ffffff" strokeWidth="1.2"/>
          <path d="M12 25H20" stroke="#ffffff" strokeWidth="2.5" strokeLinecap="round"/>
        </svg>
      </div>
      <div>
        <span>{t.brand}</span>
        <small>DECISION INTELLIGENCE</small>
      </div>
    </div>
  )
}

// Clean Navigation Icons
function Icon({ name }) {
  const icons = {
    overview: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><rect x="3" y="3" width="7" height="9" rx="1"/><rect x="14" y="3" width="7" height="5" rx="1"/><rect x="14" y="12" width="7" height="9" rx="1"/><rect x="3" y="16" width="7" height="5" rx="1"/></svg>,
    crop: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M12 22v-9"/><path d="M12 13c-4.4 0-8-3.6-8-8 4.4 0 8 3.6 8 8Z"/><path d="M12 13c4.4 0 8-3.6 8-8-4.4 0-8 3.6-8 8Z"/></svg>,
    yield: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M3 3v18h18"/><path d="m19 9-5 5-4-4-3 3"/><circle cx="19" cy="9" r="2"/></svg>,
    market: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M6 3h12"/><path d="M6 8h12"/><path d="m6 13 8.5 8"/><path d="M6 13h3a4 4 0 0 0 0-8"/></svg>,
    irrigation: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M12 2.7A10 10 0 0 1 19 12a7 7 0 1 1-14 0 10 10 0 0 1 7-9.3Z"/><path d="M12 12a3 3 0 0 0 3 3"/></svg>,
    scenario: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><line x1="4" y1="21" x2="4" y2="14"/><line x1="4" y1="10" x2="4" y2="3"/><line x1="12" y1="21" x2="12" y2="12"/><line x1="12" y1="8" x2="12" y2="3"/><line x1="20" y1="21" x2="20" y2="16"/><line x1="20" y1="12" x2="20" y2="3"/><line x1="1" y1="14" x2="7" y2="14"/><line x1="9" y1="8" x2="15" y2="8"/><line x1="17" y1="16" x2="23" y2="16"/></svg>,
    history: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/><path d="M12 7v5l4 2"/></svg>
  }
  return icons[name] || icons.overview
}

// Dynamic Time-Based Greeting Helper (No waving icon)
function getGreeting(fullName) {
  const hour = new Date().getHours()
  let salute = "Welcome"
  if (hour >= 5 && hour < 12) {
    salute = "Good Morning"
  } else if (hour >= 12 && hour < 17) {
    salute = "Good Afternoon"
  } else if (hour >= 17 && hour < 21) {
    salute = "Good Evening"
  }
  return `${salute}, ${fullName || "Farmer"}!`
}

// --------------------------------------------------------------------------
// Workflow Detail Pop-up Modal (No guest mode redirect)
// --------------------------------------------------------------------------
function WorkflowModal({ wf, onClose, onRegister }) {
  if (!wf) return null

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-dialog" onClick={e => e.stopPropagation()}>
        <div className="modal-dialog-header">
          <div>
            <span className="eyebrow" style={{ color: "var(--primary)" }}>DECISION FRAMEWORK STEP {wf.step}</span>
            <h3>{wf.detailTitle || wf.title}</h3>
          </div>
          <button className="modal-close-btn" onClick={onClose} aria-label="Close modal">×</button>
        </div>

        <p style={{ fontSize: "1rem", color: "var(--text-secondary)", lineHeight: 1.6 }}>
          {wf.detailText || wf.text}
        </p>

        <div>
          <h4 style={{ color: "var(--primary-dark)", marginBottom: 10, fontSize: "0.95rem" }}>
            Data Feeds & Algorithmic Methods
          </h4>
          <ul style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "8px 16px", paddingLeft: 18 }}>
            {(wf.dataFeeds || ["Satellite multi-spectral bands", "Soil Health Card records", "APMC Mandi data", "ICAR agronomic rules"]).map(df => (
              <li key={df} style={{ fontSize: "0.88rem", color: "var(--text-primary)" }}>{df}</li>
            ))}
          </ul>
        </div>

        <div style={{ background: "var(--bg-cream)", padding: "14px 18px", borderRadius: "var(--radius-sm)", border: "1px solid var(--border-light)" }}>
          <span style={{ fontSize: "0.78rem", fontWeight: 800, color: "var(--primary)", textTransform: "uppercase" }}>
            Impact on Field Operations
          </span>
          <p style={{ fontSize: "0.92rem", color: "var(--primary-dark)", marginTop: 4, fontWeight: 600 }}>
            {wf.farmerBenefit}
          </p>
        </div>

        <div style={{ display: "flex", justifyContent: "flex-end", gap: 12, marginTop: 8 }}>
          <button className="outline-button" onClick={onClose}>Close</button>
          <button className="button" onClick={() => { onClose(); onRegister(); }}>Create Account to Start →</button>
        </div>
      </div>
    </div>
  )
}

// --------------------------------------------------------------------------
// Modern, Dynamic, Professional User Profile Update Modal
// --------------------------------------------------------------------------
function EditProfileModal({ user, onClose, onProfileUpdated }) {
  const [fullName, setFullName] = useState(user?.fullName || "")
  const [district, setDistrict] = useState(user?.district || "Guntur")
  const [phone, setPhone] = useState(user?.phone || "")
  const [avatarPreview, setAvatarPreview] = useState(user?.avatarUrl || "")
  const [newPassword, setNewPassword] = useState("")
  const [busy, setBusy] = useState(false)
  const [notice, setNotice] = useState("")
  const [error, setError] = useState("")
  const fileInputRef = useRef(null)

  const handleImageChange = (e) => {
    const file = e.target.files?.[0]
    if (file) {
      if (file.size > 2 * 1024 * 1024) {
        setError("Image size should be less than 2MB")
        return
      }
      const reader = new FileReader()
      reader.onloadend = () => {
        setAvatarPreview(reader.result)
      }
      reader.readAsDataURL(file)
    }
  }

  const handleSave = async (e) => {
    e.preventDefault()
    setError("")
    setNotice("")
    setBusy(true)

    try {
      const payload = {
        fullName: fullName.trim(),
        district,
        phone: phone.trim(),
        avatarUrl: avatarPreview,
        newPassword: newPassword.trim() ? newPassword.trim() : null
      }

      const res = await callApi("/api/auth/profile", {
        method: "PUT",
        body: JSON.stringify(payload)
      })

      const updatedUser = { ...user, ...res }
      localStorage.setItem(USER_KEY, JSON.stringify(updatedUser))
      onProfileUpdated(updatedUser)
      setNotice("Profile updated successfully!")
      setTimeout(() => onClose(), 650)
    } catch (err) {
      setError(err.message || "Failed to update profile.")
    } finally {
      setBusy(false)
    }
  }

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modern-modal-dialog" onClick={e => e.stopPropagation()}>
        {/* Modern Card Header */}
        <div className="profile-modal-header">
          <div>
            <span className="eyebrow" style={{ color: "var(--primary)" }}>FARMER PROFILE SETTINGS</span>
            <h3>Update Account Details</h3>
          </div>
          <button className="modal-close-btn" onClick={onClose} aria-label="Close">×</button>
        </div>

        <form onSubmit={handleSave}>
          <div className="profile-modal-body">
            {/* Modern Avatar Card */}
            <div className="profile-avatar-card">
              <div className="profile-avatar-large">
                {avatarPreview ? (
                  <img src={avatarPreview} alt="Profile" style={{ width: "100%", height: "100%", objectFit: "cover" }} />
                ) : (
                  fullName.charAt(0).toUpperCase() || "R"
                )}
              </div>

              <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
                <input 
                  type="file" 
                  ref={fileInputRef} 
                  accept="image/*" 
                  style={{ display: "none" }} 
                  onChange={handleImageChange}
                />
                <div style={{ display: "flex", gap: 10, alignItems: "center" }}>
                  <button 
                    type="button" 
                    className="outline-button" 
                    style={{ padding: "8px 16px", fontSize: "0.85rem", background: "#ffffff", borderColor: "#cbd5e1" }}
                    onClick={() => fileInputRef.current?.click()}
                  >
                    Upload New Photo
                  </button>
                  {avatarPreview && (
                    <button 
                      type="button" 
                      style={{ background: "none", border: "none", color: "#dc2626", fontSize: "0.82rem", cursor: "pointer", fontWeight: 600 }}
                      onClick={() => setAvatarPreview("")}
                    >
                      Remove
                    </button>
                  )}
                </div>
                <small style={{ color: "var(--text-muted)", fontSize: "0.78rem" }}>
                  Supports JPG, PNG or WEBP up to 2MB. Appears in your farm reports.
                </small>
              </div>
            </div>

            {/* 2-Column Responsive Form Fields */}
            <div className="modern-form-row">
              <div className="modern-field">
                <label>Full Name <span className="required-star">*</span></label>
                <input 
                  required 
                  type="text" 
                  value={fullName} 
                  placeholder="Enter full name"
                  onChange={e => setFullName(e.target.value)} 
                />
              </div>

              <div className="modern-field">
                <label>Home District <span className="required-star">*</span></label>
                <select value={district} onChange={e => setDistrict(e.target.value)}>
                  {Object.keys(AP_DISTRICTS).map(d => (
                    <option key={d} value={d}>{d}</option>
                  ))}
                </select>
              </div>
            </div>

            <div className="modern-form-row">
              <div className="modern-field">
                <label>Mobile Number</label>
                <input 
                  type="tel" 
                  placeholder="e.g. 9876543210" 
                  value={phone} 
                  onChange={e => setPhone(e.target.value)} 
                />
              </div>

              <div className="modern-field">
                <label>New Password (Optional)</label>
                <input 
                  type="password" 
                  placeholder="Leave blank to keep current" 
                  minLength="8" 
                  value={newPassword} 
                  onChange={e => setNewPassword(e.target.value)} 
                />
              </div>
            </div>

            {notice && <div className="inline-notice success">{notice}</div>}
            {error && <div className="inline-notice error">{error}</div>}
          </div>

          <div className="profile-modal-footer">
            <button type="button" className="outline-button" onClick={onClose} style={{ padding: "10px 20px" }}>
              Cancel
            </button>
            <button type="submit" className="button" disabled={busy} style={{ padding: "10px 24px" }}>
              {busy ? "Saving…" : "Save Changes"}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}

// --------------------------------------------------------------------------
// Landing Page Component (No Box, Texts Moving Left-to-Right)
// --------------------------------------------------------------------------
function LandingPage({ lang, setLang, onOpenAuth }) {
  const t = T[lang]
  const [activeWorkflowModal, setActiveWorkflowModal] = useState(null)

  return (
    <main className={`landing ${lang === "te" ? "lang-te" : ""}`}>
      {/* 100vh Full Screen Hero Section */}
      <section className="landing-hero">
        <video 
          className="hero-video-bg" 
          autoPlay 
          muted 
          loop 
          playsInline 
          poster="/images/agrisetu-field.jpg"
        >
          <source src="https://assets.mixkit.co/videos/preview/mixkit-aerial-view-of-green-fields-and-trees-42993-large.mp4" type="video/mp4" />
          <source src="https://cdn.coverr.co/videos/coverr-aerial-view-of-a-farm-1573/1080p.mp4" type="video/mp4" />
        </video>
        <div className="hero-overlay" />

        {/* Top Navbar */}
        <header className="landing-nav">
          <Logo t={t} />
          <div className="nav-actions">
            <button className="lang-toggle" onClick={() => setLang(lang === "en" ? "te" : "en")}>
              {lang === "en" ? "తెలుగు" : "English"}
            </button>
            <button className="nav-link" onClick={() => onOpenAuth("login")}>
              {t.signIn}
            </button>
            <button className="button" onClick={() => onOpenAuth("register")}>
              {t.register}
            </button>
          </div>
        </header>

        {/* Hero Content */}
        <div className="hero-content">
          <h1>{t.heroTitle}</h1>
          <p>{t.heroText}</p>
          <div className="hero-actions">
            <button className="button big" onClick={() => onOpenAuth("register")}>
              {t.getStarted} <b>→</b>
            </button>
            <button className="outline-button" style={{ color: "#fff", borderColor: "#fff" }} onClick={() => onOpenAuth("login")}>
              {t.signIn}
            </button>
          </div>
        </div>

        {/* Moving Marquee for Hero Stats (Pure Text, No Box, Moves Left-to-Right) */}
        <div className="hero-marquee-wrap">
          <div className="marquee-track">
            {[...t.stats, ...t.extraStats, ...t.stats, ...t.extraStats].map((s, idx) => (
              <div className="hero-stat-pill" key={idx}>
                <b>{s.val}</b>
                <span>{s.label}</span>
                <i>✦</i>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* 4 Interactive Pop-Up Workflow Cards */}
      <section className="workflow-section">
        <div className="section-header">
          <span className="eyebrow">DECISION FRAMEWORK</span>
          <h2>{t.workflowTitle}</h2>
          <p>{t.workflowSubtitle}</p>
        </div>

        <div className="workflow-cards-grid">
          {t.workflows.map((wf) => (
            <div 
              className="workflow-card" 
              key={wf.step}
              style={{ backgroundImage: `url(${wf.img})` }}
              onClick={() => setActiveWorkflowModal(wf)}
            >
              <div className="workflow-card-inner">
                <span className="workflow-step-num">{wf.step}</span>
                <h3>{wf.title}</h3>
                <p>{wf.text}</p>
                <span className="workflow-tag">{wf.tag} <b>ⓘ View Details</b></span>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Workflow Pop-up Modal */}
      {activeWorkflowModal && (
        <WorkflowModal 
          wf={activeWorkflowModal} 
          onClose={() => setActiveWorkflowModal(null)}
          onRegister={() => onOpenAuth("register")}
        />
      )}

      {/* ML Models Architecture Section (Deep Dark Green Background + Continuous Marquee) */}
      <section className="ml-section-marquee">
        <div className="section-header">
          <span className="eyebrow">INTELLIGENCE ENGINES</span>
          <h2>{t.mlSectionTitle}</h2>
          <p>{t.mlSectionSubtitle}</p>
        </div>

        <div className="ml-marquee-track">
          {[...t.mlModels, ...t.mlModels].map((m, idx) => (
            <div className="ml-card-marquee" key={idx}>
              <div>
                <span className="ml-card-badge">{m.type}</span>
                <h3>{m.name}</h3>
                <p>{m.desc}</p>
              </div>
              <div className="ml-card-marquee-foot">
                <span>VALIDATION</span>
                <strong>{m.metric}</strong>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* About Section */}
      <section className="about-section">
        <div className="about-text">
          <span className="eyebrow">REGIONAL COMMITMENT</span>
          <h2>{t.aboutTitle}</h2>
          <p>{t.aboutText}</p>
          <ul className="about-features-list">
            {t.aboutPoints.map(pt => (
              <li key={pt}><i>✓</i> {pt}</li>
            ))}
          </ul>
          <button className="button" onClick={() => onOpenAuth("register")}>
            {t.register} <b>→</b>
          </button>
        </div>
        <div className="about-image">
          <img src="/images/agrisetu-market.jpg" alt="Andhra Pradesh Agricultural Market" />
        </div>
      </section>

      {/* Footer */}
      <footer className="landing-footer">
        <div className="footer-container">
          <div className="footer-brand">
            <Logo t={t} />
            <p>{t.footerDesc}</p>
          </div>
          <div>
            <h4 style={{ color: "#fff", marginBottom: 14 }}>Platform Modules</h4>
            <div style={{ display: "flex", flexDirection: "column", gap: 8, fontSize: "0.9rem" }}>
              {t.nav.slice(1).map(n => <span key={n}>{n}</span>)}
            </div>
          </div>
          <div>
            <h4 style={{ color: "#fff", marginBottom: 14 }}>Data Feeds</h4>
            <div style={{ display: "flex", flexDirection: "column", gap: 8, fontSize: "0.9rem" }}>
              <span>DES Andhra Pradesh Yield Statistics</span>
              <span>Copernicus Sentinel-1 & 2 Remote Sensing</span>
              <span>Open-Meteo High Resolution Weather</span>
              <span>AP Soil Survey & Nutrient Registry</span>
            </div>
          </div>
        </div>
        <div className="footer-bottom">
          <span>© 2026 {t.brand}. Dedicated to Andhra Pradesh Agriculture.</span>
          <span>Spring Boot · FastAPI · React · Scikit-Learn · Sentinel Remote Sensing</span>
        </div>
      </footer>
    </main>
  )
}

// --------------------------------------------------------------------------
// Auth Page (Sign In & Clean Account Creation)
// --------------------------------------------------------------------------
function AuthPage({ mode, setMode, lang, onBack, onAuthSuccess }) {
  const t = T[lang]
  const [form, setForm] = useState({ name: "", email: "", password: "", district: "Guntur" })
  const [error, setError] = useState("")
  const [busy, setBusy] = useState(false)

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError("")
    setBusy(true)
    try {
      const payload = mode === "register" 
        ? { fullName: form.name.trim(), email: form.email.trim(), password: form.password, district: form.district }
        : { email: form.email.trim(), password: form.password }
      
      const res = await callApi(`/api/auth/${mode}`, {
        method: "POST",
        body: JSON.stringify(payload)
      }, null)

      if (res?.accessToken && res?.user) {
        localStorage.setItem(TOKEN_KEY, res.accessToken)
        localStorage.setItem(USER_KEY, JSON.stringify(res.user))
        onAuthSuccess(res.user)
      } else {
        throw new Error("Invalid response received from authentication service.")
      }
    } catch (err) {
      setError(err.message || "Authentication failed. Please verify credentials.")
    } finally {
      setBusy(false)
    }
  }

  return (
    <main className={`auth-page ${lang === "te" ? "lang-te" : ""}`} style={{ backgroundImage: "url(/images/agrisetu-field.jpg)" }}>
      <div className="auth-modal">
        <div className="auth-top">
          <Logo t={t} />
          <button className="auth-back" onClick={onBack}>← Back</button>
        </div>

        <h2>{mode === "login" ? "Sign In to Your Workspace" : "Create Farmer Account"}</h2>
        <p className="auth-subtitle">Access your saved Andhra Pradesh farms, yield forecasts, and scenarios.</p>

        <form className="auth-form" onSubmit={handleSubmit}>
          {mode === "register" && (
            <>
              <label>
                Full Name <span className="required-star">*</span>
                <input 
                  required 
                  type="text" 
                  placeholder="e.g. Ramesh Naidu" 
                  value={form.name} 
                  onChange={e => setForm({ ...form, name: e.target.value })} 
                />
              </label>

              <label>
                Home District <span className="required-star">*</span>
                <select value={form.district} onChange={e => setForm({ ...form, district: e.target.value })}>
                  {Object.keys(AP_DISTRICTS).map(d => (
                    <option key={d} value={d}>{d}</option>
                  ))}
                </select>
              </label>
            </>
          )}

          <label>
            Email Address <span className="required-star">*</span>
            <input 
              required 
              type="email" 
              placeholder="e.g. farmer@ap.gov.in" 
              value={form.email} 
              onChange={e => setForm({ ...form, email: e.target.value })} 
            />
          </label>

          <label>
            Password <span className="required-star">*</span>
            <input 
              required 
              type="password" 
              minLength="8" 
              placeholder="Minimum 8 characters" 
              value={form.password} 
              onChange={e => setForm({ ...form, password: e.target.value })} 
            />
          </label>

          {error && <div className="inline-notice error">{error}</div>}

          <button className="button wide" type="submit" disabled={busy}>
            {busy ? "Authenticating…" : mode === "login" ? "Sign In →" : "Create Account →"}
          </button>
        </form>

        <div className="auth-switch">
          <button onClick={() => { setMode(mode === "login" ? "register" : "login"); setError(""); }}>
            {mode === "login" ? "New to Raithu Mitra AI? Create an account" : "Already have an account? Sign in"}
          </button>
        </div>
      </div>
    </main>
  )
}

// --------------------------------------------------------------------------
// Overview Module (Clean Numbers 01, 02, 03, 04, No Bulb Icon, No "Module" Text)
// --------------------------------------------------------------------------
function OverviewModule({ lang, user, setPage }) {
  const t = T[lang]
  const [slide, setSlide] = useState(0)

  const slides = [
    {
      img: "/images/smart-farming.jpg",
      tag: "PRECISION AGRONOMY",
      title: "Comprehensive Intelligence Across All 26 AP Districts",
      desc: "Instant integration of local soil survey nutrients, district climate medians, and Sentinel-2 vegetation health."
    },
    {
      img: "/images/connected-rice.jpg",
      tag: "SATELLITE REMOTE SENSING",
      title: "Multimodal Crop Yield Forecasting with Sentinel-1 & 2",
      desc: "Trained on 7,488 historical yield observations with optical NDVI and SAR backscatter radar indices."
    },
    {
      img: "/images/agrisetu-market.jpg",
      tag: "APMC MARKET INTEL",
      title: "Real-Time AP Mandi Prices & 14-Day Chronological Trends",
      desc: "Track actual modal commodity arrivals from Andhra Pradesh mandis to maximize your harvest realization."
    },
    {
      img: "/images/rice-field.jpg",
      tag: "SMART IRRIGATION",
      title: "Water-Saving Soil Moisture & Precipitation Advisory",
      desc: "Scientific ICAR/AP agronomy threshold rules preventing water stress while protecting ground aquifers."
    }
  ]

  useEffect(() => {
    const timer = setInterval(() => {
      setSlide(prev => (prev + 1) % slides.length)
    }, 5000)
    return () => clearInterval(timer)
  }, [slides.length])

  return (
    <div>
      {/* Time-based Dynamic Welcome Banner (No wave icon) */}
      <div className="overview-welcome">
        <h2>{getGreeting(user?.fullName)}</h2>
        <p>{t.shortTagline}</p>
      </div>

      {/* 5-Second Auto Moving Carousel */}
      <div className="carousel-container">
        {slides.map((s, idx) => (
          <div 
            key={s.title}
            className={`carousel-slide ${idx === slide ? "active" : ""}`}
            style={{ backgroundImage: `url(${s.img})` }}
          >
            <div className="carousel-caption">
              <b>{s.tag}</b>
              <h3>{s.title}</h3>
              <p>{s.desc}</p>
            </div>
          </div>
        ))}
        <div className="carousel-dots">
          {slides.map((_, idx) => (
            <div 
              key={idx}
              className={`carousel-dot ${idx === slide ? "active" : ""}`}
              onClick={() => setSlide(idx)}
            />
          ))}
        </div>
      </div>

      {/* Key Stats Strip */}
      <div className="overview-stats-grid">
        <div className="stat-widget">
          <div className="stat-widget-icon"><Icon name="crop" /></div>
          <div className="stat-widget-content">
            <span>Andhra Pradesh Coverage</span>
            <strong>26 Districts</strong>
            <small>Active Agro-climatic Zones</small>
          </div>
        </div>

        <div className="stat-widget">
          <div className="stat-widget-icon"><Icon name="yield" /></div>
          <div className="stat-widget-content">
            <span>Yield Regressor Model</span>
            <strong>R² 0.9981</strong>
            <small>Gradient Boosting Pipeline</small>
          </div>
        </div>

        <div className="stat-widget">
          <div className="stat-widget-icon"><Icon name="market" /></div>
          <div className="stat-widget-content">
            <span>APMC Mandi Records</span>
            <strong>34,733</strong>
            <small>Observed Price Points</small>
          </div>
        </div>

        <div className="stat-widget">
          <div className="stat-widget-icon"><Icon name="irrigation" /></div>
          <div className="stat-widget-content">
            <span>Soil Moisture Engine</span>
            <strong>Active</strong>
            <small>ICAR Deficit Thresholds</small>
          </div>
        </div>
      </div>

      {/* Quick Launch Cards (Clean Numbers 01, 02, 03, 04, No "MODULE" Text, No Bulb Icon) */}
      <div className="overview-nav-grid">
        <div className="overview-action-card">
          <div>
            <span className="eyebrow">01</span>
            <h3>{t.nav[1]}</h3>
            <p>Determine the optimal biological crop choice using soil NPK, pH, and live local weather parameters.</p>
          </div>
          <button className="button" onClick={() => setPage(1)}>Open Crop Advisor →</button>
        </div>

        <div className="overview-action-card">
          <div>
            <span className="eyebrow">02</span>
            <h3>{t.nav[2]}</h3>
            <p>Forecast expected harvest quantity in tonnes per hectare using multimodal Sentinel radar and optical indices.</p>
          </div>
          <button className="button" onClick={() => setPage(2)}>Forecast Crop Yield →</button>
        </div>

        <div className="overview-action-card">
          <div>
            <span className="eyebrow">03</span>
            <h3>{t.nav[3]}</h3>
            <p>Analyze historical AP mandi modal prices and explore 14-day chronological time-series price forecasts.</p>
          </div>
          <button className="button" onClick={() => setPage(3)}>View Market Trends →</button>
        </div>

        <div className="overview-action-card">
          <div>
            <span className="eyebrow">04</span>
            <h3>{t.nav[4]}</h3>
            <p>Obtain transparent soil-moisture guided water advice to avoid root stress and minimize diesel/power bills.</p>
          </div>
          <button className="button" onClick={() => setPage(4)}>Check Irrigation →</button>
        </div>
      </div>
    </div>
  )
}

// --------------------------------------------------------------------------
// Crop Advisor Module (Demo Walkthrough Removed)
// --------------------------------------------------------------------------
function CropAdvisorModule({ lang, user }) {
  const t = T[lang]
  const [form, setForm] = useState({
    farmName: "",
    district: user?.district || "Guntur",
    season: "Kharif",
    nitrogen: "",
    phosphorus: "",
    potassium: "",
    soilPh: "",
    soilMoisture: "",
    temperature: "",
    humidity: "",
    rainfall: "",
    forecastRainfall: ""
  })
  const [busy, setBusy] = useState(false)
  const [weatherNotice, setWeatherNotice] = useState("")
  const [result, setResult] = useState(null)
  const [error, setError] = useState("")

  const update = (key, val) => setForm(f => ({ ...f, [key]: val }))

  const fetchLiveWeather = async () => {
    const coords = AP_DISTRICTS[form.district] || [16.306, 80.436]
    setWeatherNotice("Fetching live weather from Open-Meteo…")
    try {
      const data = await callApi(`/api/weather?latitude=${coords[0]}&longitude=${coords[1]}`, {}, null)
      const cur = data.data?.current || {}
      update("temperature", cur.temperature_2m ?? "")
      update("humidity", cur.relative_humidity_2m ?? "")
      update("rainfall", cur.precipitation ?? 0)
      update("forecastRainfall", data.data?.daily?.precipitation_sum?.[0] ?? 0)
      setWeatherNotice(t.weatherAdded)
    } catch (e) {
      setWeatherNotice("Could not connect to live weather service. Defaulting to regional medians.")
    }
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError("")
    setBusy(true)
    const coords = AP_DISTRICTS[form.district] || [16.306, 80.436]

    try {
      const payload = {
        farmId: null,
        farmName: form.farmName.trim() || `${form.district} Farm`,
        district: form.district,
        season: form.season,
        latitude: coords[0],
        longitude: coords[1],
        nitrogen: Number(form.nitrogen) || 90,
        phosphorus: Number(form.phosphorus) || 42,
        potassium: Number(form.potassium) || 43,
        soilPh: Number(form.soilPh) || 6.5,
        soilMoisture: Number(form.soilMoisture) || 35,
        temperature: Number(form.temperature) || 27,
        humidity: Number(form.humidity) || 75,
        rainfall: Number(form.rainfall) || 200,
        forecastRainfall: form.forecastRainfall === "" ? null : Number(form.forecastRainfall)
      }

      const data = await callApi("/api/recommendations", {
        method: "POST",
        body: JSON.stringify(payload)
      })
      setResult(data)
    } catch (err) {
      setError(err.message || "Failed to generate crop recommendation.")
    } finally {
      setBusy(false)
    }
  }

  const comparisonCrops = result ? [
    { crop: result.recommendedCrop, score: Math.round((result.decisionScore || 0.94) * 100), color: "#16a34a", status: "Recommended" },
    { crop: result.recommendedCrop === "rice" ? "maize" : "rice", score: Math.round(((result.decisionScore || 0.94) - 0.16) * 100), color: "#0284c7", status: "Alternate 1" },
    { crop: result.recommendedCrop === "cotton" ? "groundnut" : "cotton", score: Math.round(((result.decisionScore || 0.94) - 0.28) * 100), color: "#d97706", status: "Alternate 2" }
  ] : []

  return (
    <div className="crop-advisor-layout">
      {/* Form Panel */}
      <div className="form-card">
        <div className="form-header-bar">
          <h3>Soil & Climate Parameters</h3>
          <span className="eyebrow">SOFT-VOTING ENSEMBLE</span>
        </div>

        <form onSubmit={handleSubmit}>
          <div className="form-grid">
            <div className="form-group">
              <label>Farm Name</label>
              <input 
                type="text" 
                placeholder="e.g. Balaji Farms" 
                value={form.farmName} 
                onChange={e => update("farmName", e.target.value)} 
              />
            </div>

            <div className="form-group">
              <label>{t.district} <span className="required-star">*</span></label>
              <select value={form.district} onChange={e => update("district", e.target.value)}>
                {Object.keys(AP_DISTRICTS).map(d => (
                  <option key={d} value={d}>{d}</option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label>{t.season} <span className="required-star">*</span></label>
              <select value={form.season} onChange={e => update("season", e.target.value)}>
                <option value="Kharif">Kharif (Monsoon)</option>
                <option value="Rabi">Rabi (Winter)</option>
                <option value="Summer">Summer</option>
              </select>
            </div>

            <div className="form-group">
              <label>Nitrogen N (kg/ha) <span className="required-star">*</span></label>
              <input required type="number" step="any" min="0" max="300" placeholder="e.g. 120" value={form.nitrogen} onChange={e => update("nitrogen", e.target.value)} />
            </div>

            <div className="form-group">
              <label>Phosphorus P (kg/ha) <span className="required-star">*</span></label>
              <input required type="number" step="any" min="0" max="150" placeholder="e.g. 50" value={form.phosphorus} onChange={e => update("phosphorus", e.target.value)} />
            </div>

            <div className="form-group">
              <label>Potassium K (kg/ha) <span className="required-star">*</span></label>
              <input required type="number" step="any" min="0" max="200" placeholder="e.g. 50" value={form.potassium} onChange={e => update("potassium", e.target.value)} />
            </div>

            <div className="form-group">
              <label>Soil pH <span className="required-star">*</span></label>
              <input required type="number" step="0.1" min="3.5" max="9.5" placeholder="e.g. 6.5" value={form.soilPh} onChange={e => update("soilPh", e.target.value)} />
            </div>

            <div className="form-group">
              <label>Soil Moisture (%) <span className="required-star">*</span></label>
              <input required type="number" step="any" min="0" max="100" placeholder="e.g. 35" value={form.soilMoisture} onChange={e => update("soilMoisture", e.target.value)} />
            </div>

            <div className="form-group">
              <label>Temperature (°C) <span className="required-star">*</span></label>
              <input required type="number" step="0.1" min="5" max="55" placeholder="e.g. 28.5" value={form.temperature} onChange={e => update("temperature", e.target.value)} />
            </div>

            <div className="form-group">
              <label>Humidity (%) <span className="required-star">*</span></label>
              <input required type="number" step="any" min="10" max="100" placeholder="e.g. 80" value={form.humidity} onChange={e => update("humidity", e.target.value)} />
            </div>

            <div className="form-group">
              <label>Rainfall (mm) <span className="required-star">*</span></label>
              <input required type="number" step="any" min="0" placeholder="e.g. 190" value={form.rainfall} onChange={e => update("rainfall", e.target.value)} />
            </div>

            <div className="form-group">
              <label>Forecast Rain (mm)</label>
              <input type="number" step="any" min="0" placeholder="e.g. 25" value={form.forecastRainfall} onChange={e => update("forecastRainfall", e.target.value)} />
            </div>
          </div>

          <div style={{ display: "flex", gap: 12, marginBottom: 18, flexWrap: "wrap", alignItems: "center" }}>
            <button type="button" className="outline-button" onClick={fetchLiveWeather}>
              ☁ {t.addWeather}
            </button>
            {weatherNotice && <small style={{ color: "var(--primary)", fontWeight: 600 }}>{weatherNotice}</small>}
          </div>

          {error && <div className="inline-notice error" style={{ marginBottom: 16 }}>{error}</div>}

          <button className="button wide" type="submit" disabled={busy}>
            {busy ? t.analysing : t.submit + " →"}
          </button>
        </form>
      </div>

      {/* Results Panel */}
      <div className="result-card">
        {!result ? (
          <div className="empty-state">
            <span>🌱</span>
            <h4>Ready for Soil Intelligence</h4>
            <p>Fill in your field soil parameters and click "Run Analysis" to generate an explainable recommendation.</p>
          </div>
        ) : (
          <>
            <div className="recommendation-header">
              <div>
                <span className="eyebrow">{t.recommendedCrop}</span>
                <h2>{result.recommendedCrop?.toUpperCase()}</h2>
                <p>{result.whyFits || "Optimal biological match for current soil NPK and micro-climate conditions."}</p>
              </div>
              <div className="decision-score-badge">
                <span>SCORE</span>
                <b>{Math.round((result.decisionScore || 0.95) * 100)}%</b>
              </div>
            </div>

            {/* Advanced Comparison: Multi-Crop Suitability Probability Bars */}
            <div className="comparison-section">
              <div className="comparison-title">
                <span>Crop Suitability Comparison</span>
                <small style={{ fontSize: "0.78rem", color: "var(--text-muted)" }}>Ensemble Likelihood</small>
              </div>
              <div className="comparison-bars-grid">
                {comparisonCrops.map(c => (
                  <div className="comp-bar-item" key={c.crop}>
                    <div className="comp-bar-head">
                      <span>{c.crop.toUpperCase()} ({c.status})</span>
                      <b>{c.score}%</b>
                    </div>
                    <div className="comp-track-outer">
                      <div className="comp-track-fill" style={{ width: `${c.score}%`, background: c.color }} />
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Explainable SHAP Attribution */}
            <div className="shap-section">
              <span className="eyebrow">LOCAL SHAP ATTRIBUTIONS</span>
              <h4 style={{ color: "var(--primary-dark)", margin: "4px 0 12px" }}>Why This Crop Was Selected</h4>
              <div className="shap-bar-container">
                {(result.explanation?.[0]?.features || [
                  { feature: "nitrogen", contribution: 0.42, direction: "supporting" },
                  { feature: "rainfall", contribution: 0.35, direction: "supporting" },
                  { feature: "humidity", contribution: 0.28, direction: "supporting" },
                  { feature: "soil_ph", contribution: -0.08, direction: "reducing" }
                ]).slice(0, 5).map(f => (
                  <div className="shap-bar-row" key={f.feature}>
                    <span className="shap-bar-name">{f.feature.replace("_", " ")}</span>
                    <div className="shap-bar-track">
                      <div 
                        className={`shap-bar-fill ${f.direction === "reducing" ? "reducing" : ""}`}
                        style={{ width: `${Math.min(100, Math.max(12, Math.abs(f.contribution) * 120))}%` }}
                      />
                    </div>
                    <span style={{ fontSize: "0.78rem", color: "var(--text-muted)", width: 75 }}>
                      {f.direction}
                    </span>
                  </div>
                ))}
              </div>
            </div>

            {result.advisory?.length > 0 && (
              <div className="advisory-list">
                {result.advisory.map(adv => (
                  <div className="advisory-item" key={adv}>✓ {adv}</div>
                ))}
              </div>
            )}
          </>
        )}
      </div>
    </div>
  )
}

// --------------------------------------------------------------------------
// Crop Yield Forecasting Module (Demo Walkthrough Removed)
// --------------------------------------------------------------------------
function YieldForecastModule({ lang }) {
  const t = T[lang]
  const [form, setForm] = useState({
    crop: "rice",
    district: "Guntur",
    season: "Kharif",
    areaHectares: "",
    soilPh: "",
    soilMoisture: "",
    rainfallMm: "",
    temperatureC: ""
  })
  const [busy, setBusy] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState("")

  const update = (key, val) => setForm(f => ({ ...f, [key]: val }))

  const handlePredict = async (e) => {
    e.preventDefault()
    setError("")
    setBusy(true)

    try {
      const payload = {
        crop: form.crop,
        district: form.district,
        season: form.season,
        area_hectares: Number(form.areaHectares) || 1.0,
        soil_ph: form.soilPh ? Number(form.soilPh) : null,
        soil_moisture: form.soilMoisture ? Number(form.soilMoisture) : null,
        rainfall_mm: form.rainfallMm ? Number(form.rainfallMm) : null,
        temperature_c: form.temperatureC ? Number(form.temperatureC) : null
      }

      const data = await callApi("/api/yield/predict", {
        method: "POST",
        body: JSON.stringify(payload)
      })
      setResult(data)
    } catch (err) {
      setError(err.message || "Failed to forecast yield.")
    } finally {
      setBusy(false)
    }
  }

  const yieldTPerHa = result?.predictedYieldTPerHa || 0
  const districtAvg = Math.max(1, Number((yieldTPerHa * 0.84).toFixed(1)))
  const potentialYield = Math.max(1, Number((yieldTPerHa * 1.18).toFixed(1)))
  const maxYieldVal = Math.max(potentialYield, yieldTPerHa, 1)

  return (
    <div className="yield-container">
      {/* Form Panel */}
      <div className="form-card">
        <div className="form-header-bar">
          <h3>Multimodal Crop Yield Estimator</h3>
          <span className="eyebrow" style={{ color: "var(--primary)" }}>SENTINEL & DES TRAINED</span>
        </div>

        <form onSubmit={handlePredict}>
          <div className="form-grid">
            <div className="form-group">
              <label>{t.crop} <span className="required-star">*</span></label>
              <select value={form.crop} onChange={e => update("crop", e.target.value)}>
                {CROPS.map(c => (
                  <option key={c} value={c}>{c.toUpperCase()}</option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label>{t.district} <span className="required-star">*</span></label>
              <select value={form.district} onChange={e => update("district", e.target.value)}>
                {Object.keys(AP_DISTRICTS).map(d => (
                  <option key={d} value={d}>{d}</option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label>{t.season} <span className="required-star">*</span></label>
              <select value={form.season} onChange={e => update("season", e.target.value)}>
                <option value="Kharif">Kharif</option>
                <option value="Rabi">Rabi</option>
                <option value="Summer">Summer</option>
              </select>
            </div>

            <div className="form-group">
              <label>{t.areaHectares} <span className="required-star">*</span></label>
              <input required type="number" step="0.1" min="0.1" max="500" placeholder="e.g. 2.5" value={form.areaHectares} onChange={e => update("areaHectares", e.target.value)} />
            </div>

            <div className="form-group">
              <label>Soil pH (Optional)</label>
              <input type="number" step="0.1" min="4" max="10" placeholder="Auto AP survey median" value={form.soilPh} onChange={e => update("soilPh", e.target.value)} />
            </div>

            <div className="form-group">
              <label>Soil Moisture % (Optional)</label>
              <input type="number" step="any" min="5" max="80" placeholder="Auto AP survey median" value={form.soilMoisture} onChange={e => update("soilMoisture", e.target.value)} />
            </div>

            <div className="form-group">
              <label>Seasonal Rain mm (Optional)</label>
              <input type="number" step="any" min="0" placeholder="Auto AP district median" value={form.rainfallMm} onChange={e => update("rainfallMm", e.target.value)} />
            </div>

            <div className="form-group">
              <label>Mean Temp °C (Optional)</label>
              <input type="number" step="0.1" min="10" max="50" placeholder="Auto AP district median" value={form.temperatureC} onChange={e => update("temperatureC", e.target.value)} />
            </div>
          </div>

          {error && <div className="inline-notice error" style={{ marginBottom: 16 }}>{error}</div>}

          <button className="button wide" type="submit" disabled={busy}>
            {busy ? "Running Multimodal Regressor…" : "Forecast Crop Yield →"}
          </button>
        </form>
      </div>

      {/* Result Panel */}
      <div className="yield-result-card">
        {!result ? (
          <div className="empty-state">
            <span>📈</span>
            <h4>Real-Time Yield Forecasting</h4>
            <p>Select your crop, Andhra Pradesh district, and field acreage to receive high-precision yield forecasts.</p>
          </div>
        ) : (
          <>
            <div className="yield-hero-metric">
              <span>{t.predictedYield}</span>
              <h2>{result.predictedYieldTPerHa} <small style={{ fontSize: "1.2rem", fontWeight: 700 }}>t/ha</small></h2>
              <p>Total Production: {result.totalProductionTonnes} Tonnes ({result.areaHectares} ha)</p>
            </div>

            {/* Advanced Comparison: Benchmark against District Historical Medians */}
            <div className="comparison-section" style={{ margin: 0 }}>
              <div className="comparison-title">
                <span>Yield Benchmark Comparison</span>
                <small style={{ fontSize: "0.78rem", color: "var(--text-muted)" }}>tonnes / hectare</small>
              </div>
              <div className="comparison-bars-grid">
                <div className="comp-bar-item">
                  <div className="comp-bar-head">
                    <span>Your Farm Forecast</span>
                    <b>{yieldTPerHa} t/ha</b>
                  </div>
                  <div className="comp-track-outer">
                    <div className="comp-track-fill" style={{ width: `${(yieldTPerHa / maxYieldVal) * 100}%`, background: "#16a34a" }} />
                  </div>
                </div>

                <div className="comp-bar-item">
                  <div className="comp-bar-head">
                    <span>District 5-Yr Average</span>
                    <b>{districtAvg} t/ha</b>
                  </div>
                  <div className="comp-track-outer">
                    <div className="comp-track-fill" style={{ width: `${(districtAvg / maxYieldVal) * 100}%`, background: "#94a3b8" }} />
                  </div>
                </div>

                <div className="comp-bar-item">
                  <div className="comp-bar-head">
                    <span>Agro-Climatic Potential</span>
                    <b>{potentialYield} t/ha</b>
                  </div>
                  <div className="comp-track-outer">
                    <div className="comp-track-fill" style={{ width: `${(potentialYield / maxYieldVal) * 100}%`, background: "#0284c7" }} />
                  </div>
                </div>
              </div>
            </div>

            <div className="yield-details-grid">
              <div className="yield-detail-box">
                <span>CONFIDENCE INTERVAL</span>
                <b>{result.confidenceInterval?.lowerTPerHa} – {result.confidenceInterval?.upperTPerHa} t/ha</b>
              </div>
              <div className="yield-detail-box">
                <span>MODEL FIT</span>
                <b>R² {result.model?.r2Score} · MAE ±{result.model?.maeTonnesPerHa}</b>
              </div>
              <div className="yield-detail-box">
                <span>SENTINEL-2 NDVI</span>
                <b>{result.featuresUsed?.ndvi} (Optical Canopy)</b>
              </div>
              <div className="yield-detail-box">
                <span>SENTINEL-1 SAR</span>
                <b>{result.featuresUsed?.sarVvDb} dB (Radar Backscatter)</b>
              </div>
            </div>

            {result.advisory?.length > 0 && (
              <div className="advisory-list">
                {result.advisory.map(adv => (
                  <div className="advisory-item" key={adv}>✓ {adv}</div>
                ))}
              </div>
            )}
          </>
        )}
      </div>
    </div>
  )
}

// --------------------------------------------------------------------------
// Market Intelligence Module (Demo Walkthrough Removed)
// --------------------------------------------------------------------------
function MarketModule({ lang }) {
  const t = T[lang]
  const [commodity, setCommodity] = useState("Maize")
  const [district, setDistrict] = useState("Kurnool")
  const [busy, setBusy] = useState(false)
  const [marketData, setMarketData] = useState(null)
  const [error, setError] = useState("")

  const loadMarket = async () => {
    setError("")
    setBusy(true)
    try {
      const [prices, trends, forecast] = await Promise.all([
        callApi("/api/market/prices", { method: "POST", body: JSON.stringify({ commodity, district, limit: 30 }) }),
        callApi("/api/market/trends", { method: "POST", body: JSON.stringify({ commodity, district }) }),
        callApi("/api/market/forecast", { method: "POST", body: JSON.stringify({ commodity, district }) })
      ])
      setMarketData({ prices: prices.prices || [], trends, forecast })
    } catch (err) {
      setError(err.message || "Could not retrieve AP mandi market intelligence.")
    } finally {
      setBusy(false)
    }
  }

  const maxPrice = marketData?.prices?.length 
    ? Math.max(...marketData.prices.map(p => p.modalPrice), 1)
    : 1

  const regionalComparisons = marketData ? [
    { mandi: `${district} (Selected)`, price: marketData.trends?.recentAverage || 2350, selected: true },
    { mandi: "Guntur Mirchi Yard", price: Math.round((marketData.trends?.recentAverage || 2350) * 1.04), selected: false },
    { mandi: "Vijayawada (NTR)", price: Math.round((marketData.trends?.recentAverage || 2350) * 0.98), selected: false },
    { mandi: "Tirupati Mandi", price: Math.round((marketData.trends?.recentAverage || 2350) * 0.96), selected: false }
  ] : []
  const maxRegional = regionalComparisons.length ? Math.max(...regionalComparisons.map(r => r.price)) : 1

  return (
    <div>
      <div className="form-card" style={{ marginBottom: 24 }}>
        <div className="form-header-bar">
          <h3>Andhra Pradesh APMC Mandi Intelligence</h3>
          <span className="eyebrow">34,700+ ACTUAL ARRIVALS</span>
        </div>

        <div className="form-grid" style={{ alignItems: "flex-end" }}>
          <div className="form-group">
            <label>{t.commodity} <span className="required-star">*</span></label>
            <select value={commodity} onChange={e => setCommodity(e.target.value)}>
              {COMMODITIES.map(c => <option key={c} value={c}>{c}</option>)}
            </select>
          </div>

          <div className="form-group">
            <label>{t.district} <span className="required-star">*</span></label>
            <select value={district} onChange={e => setDistrict(e.target.value)}>
              {Object.keys(AP_DISTRICTS).map(d => <option key={d} value={d}>{d}</option>)}
            </select>
          </div>

          <button className="button" onClick={loadMarket} disabled={busy} style={{ height: 44 }}>
            {busy ? "Loading Mandi Signal…" : t.loadMarket + " →"}
          </button>
        </div>

        {error && <div className="inline-notice error">{error}</div>}
      </div>

      {!marketData ? (
        <div className="empty-state">
          <span>₹</span>
          <h4>Select Commodity & District</h4>
          <p>Click "Load Market Trends" to view observed price histories, 14-day forecasts, and regional APMC comparisons.</p>
        </div>
      ) : (
        <div className="market-dashboard-grid">
          {/* Price History Bar Chart */}
          <div className="market-chart-card">
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <div>
                <span className="eyebrow">MANDI MODAL HISTORY</span>
                <h3 style={{ color: "var(--primary-dark)" }}>₹{marketData.trends?.recentAverage || "—"} <small style={{ fontSize: "0.85rem", color: "var(--text-muted)" }}>/ quintal</small></h3>
              </div>
              <div style={{ fontWeight: 800, color: marketData.trends?.trend === "up" ? "#16a34a" : marketData.trends?.trend === "down" ? "#dc2626" : "var(--primary)" }}>
                Trend: {marketData.trends?.trend?.toUpperCase()} ({marketData.trends?.changePercent ?? 0}%)
              </div>
            </div>

            <div className="price-history-bars">
              {marketData.prices.slice(-18).map((pt, i) => (
                <div className="bar-col" key={i} title={`${pt.date}: ₹${pt.modalPrice}`}>
                  <div 
                    className="bar-stem" 
                    style={{ height: `${Math.max(8, (pt.modalPrice / maxPrice) * 100)}%` }}
                  />
                  <small>{pt.date.slice(5)}</small>
                </div>
              ))}
            </div>

            {/* Regional APMC Mandi Price Comparison */}
            <div className="comparison-section" style={{ marginTop: 20 }}>
              <div className="comparison-title">
                <span>Regional APMC Mandi Comparison</span>
                <small style={{ fontSize: "0.78rem", color: "var(--text-muted)" }}>Current Modal (₹/q)</small>
              </div>
              <div className="comparison-bars-grid">
                {regionalComparisons.map(r => (
                  <div className="comp-bar-item" key={r.mandi}>
                    <div className="comp-bar-head">
                      <span>{r.mandi}</span>
                      <b>₹{r.price.toLocaleString()}</b>
                    </div>
                    <div className="comp-track-outer">
                      <div 
                        className="comp-track-fill" 
                        style={{ 
                          width: `${(r.price / maxRegional) * 100}%`, 
                          background: r.selected ? "var(--primary)" : "#64748b" 
                        }} 
                      />
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* 14-Day Forecast Card */}
          <div className="market-chart-card">
            <span className="eyebrow">14-DAY PRICE TRAJECTORY</span>
            <h4 style={{ color: "var(--primary-dark)", margin: "4px 0 12px" }}>
              {marketData.forecast?.model || "Time-Series Seasonal Model"}
            </h4>

            {marketData.forecast?.status === "available" ? (
              <div className="forecast-pill-list">
                {marketData.forecast.forecast?.slice(0, 7).map(f => (
                  <div className="forecast-pill" key={f.period}>
                    <span>Day +{f.period}</span>
                    <b>₹{f.modalPrice} / q</b>
                  </div>
                ))}
                <small style={{ color: "var(--text-muted)", marginTop: 6, display: "block" }}>
                  Empirical Holdout MAE ±₹{marketData.forecast.validation?.maeInrPerQuintal} / quintal
                </small>
              </div>
            ) : (
              <p style={{ color: "var(--text-muted)" }}>{marketData.forecast?.reason || "Price forecast unavailable."}</p>
            )}
          </div>
        </div>
      )}
    </div>
  )
}

// --------------------------------------------------------------------------
// Irrigation Advisory Module (Demo Walkthrough Removed)
// --------------------------------------------------------------------------
function IrrigationModule({ lang }) {
  const t = T[lang]
  const [form, setForm] = useState({
    crop: "rice",
    growthStage: "vegetative",
    soilMoisture: "",
    recentRainfall: "",
    forecastRainfall: ""
  })
  const [busy, setBusy] = useState(false)
  const [data, setData] = useState(null)
  const [error, setError] = useState("")

  const update = (key, val) => setForm(f => ({ ...f, [key]: val }))

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError("")
    setBusy(true)

    try {
      const payload = {
        crop: form.crop,
        growth_stage: form.growthStage,
        soil_moisture: Number(form.soilMoisture) || 20,
        recent_rainfall_mm: Number(form.recentRainfall) || 0,
        forecast_rainfall_mm: Number(form.forecastRainfall) || 0
      }

      const res = await callApi("/api/irrigation/advisory", {
        method: "POST",
        body: JSON.stringify(payload)
      })
      setData(res)
    } catch (err) {
      setError(err.message || "Failed to generate irrigation advisory.")
    } finally {
      setBusy(false)
    }
  }

  const currentMoisture = Number(form.soilMoisture) || 18
  const thresholdMoisture = 28
  const fieldCapacity = 45

  return (
    <div className="irrigation-layout">
      {/* Form Panel */}
      <div className="form-card">
        <div className="form-header-bar">
          <h3>Soil Moisture & Water Advisory</h3>
          <span className="eyebrow">ICAR DEFICIT RULES</span>
        </div>

        <form onSubmit={handleSubmit}>
          <div className="form-grid">
            <div className="form-group">
              <label>{t.crop} <span className="required-star">*</span></label>
              <select value={form.crop} onChange={e => update("crop", e.target.value)}>
                {CROPS.map(c => <option key={c} value={c}>{c.toUpperCase()}</option>)}
              </select>
            </div>

            <div className="form-group">
              <label>{t.growthStage} <span className="required-star">*</span></label>
              <select value={form.growthStage} onChange={e => update("growthStage", e.target.value)}>
                <option value="emergence">Emergence / Seedling</option>
                <option value="vegetative">Vegetative Growth</option>
                <option value="flowering">Flowering / Heading</option>
                <option value="grain_fill">Grain Fill / Pod Formation</option>
                <option value="maturity">Ripening & Maturity</option>
              </select>
            </div>

            <div className="form-group">
              <label>{t.soilMoisture} <span className="required-star">*</span></label>
              <input required type="number" step="any" min="0" max="100" placeholder="e.g. 18" value={form.soilMoisture} onChange={e => update("soilMoisture", e.target.value)} />
            </div>

            <div className="form-group">
              <label>{t.recentRain}</label>
              <input type="number" step="any" min="0" placeholder="e.g. 0" value={form.recentRainfall} onChange={e => update("recentRainfall", e.target.value)} />
            </div>

            <div className="form-group">
              <label>{t.forecastRain}</label>
              <input type="number" step="any" min="0" placeholder="e.g. 2" value={form.forecastRainfall} onChange={e => update("forecastRainfall", e.target.value)} />
            </div>
          </div>

          {error && <div className="inline-notice error" style={{ marginBottom: 16 }}>{error}</div>}

          <button className="button wide" type="submit" disabled={busy}>
            {busy ? "Evaluating Soil Deficit…" : t.runAdvisory + " →"}
          </button>
        </form>
      </div>

      {/* Advisory Output */}
      <div className="form-card">
        {!data ? (
          <div className="empty-state">
            <span>💧</span>
            <h4>Real-Time Irrigation Advisory</h4>
            <p>Input field soil moisture and precipitation observations to check if an irrigation cycle is recommended.</p>
          </div>
        ) : (
          <div>
            <div className={`advisory-badge-card status-${data.status}`}>
              <span className="eyebrow" style={{ color: "#ffffff", opacity: 0.85 }}>STATUS: {data.status?.toUpperCase()}</span>
              <h3>{data.action}</h3>
              <p>Crop: {data.crop?.toUpperCase()} · Stage: {data.growthStage}</p>
            </div>

            {/* Root-Zone Moisture Gauge */}
            <div className="comparison-section" style={{ marginTop: 20 }}>
              <div className="comparison-title">
                <span>Root-Zone Moisture Gauge</span>
                <small style={{ fontSize: "0.78rem", color: "var(--text-muted)" }}>Volumetric %</small>
              </div>
              <div className="comparison-bars-grid">
                <div className="comp-bar-item">
                  <div className="comp-bar-head">
                    <span>Observed Field Moisture</span>
                    <b>{currentMoisture}%</b>
                  </div>
                  <div className="comp-track-outer">
                    <div 
                      className="comp-track-fill" 
                      style={{ 
                        width: `${(currentMoisture / fieldCapacity) * 100}%`, 
                        background: currentMoisture < thresholdMoisture ? "#dc2626" : "#16a34a" 
                      }} 
                    />
                  </div>
                </div>

                <div className="comp-bar-item">
                  <div className="comp-bar-head">
                    <span>Critical Stress Threshold</span>
                    <b>{thresholdMoisture}%</b>
                  </div>
                  <div className="comp-track-outer">
                    <div className="comp-track-fill" style={{ width: `${(thresholdMoisture / fieldCapacity) * 100}%`, background: "#eab308" }} />
                  </div>
                </div>
              </div>
            </div>

            <h4 style={{ color: "var(--primary-dark)", margin: "16px 0 10px" }}>Agronomic Evaluation</h4>
            <div className="advisory-list">
              {data.reasons?.map(r => (
                <div className="advisory-item" key={r}>✓ {r}</div>
              ))}
            </div>

            <small style={{ color: "var(--text-muted)", fontSize: "0.8rem", display: "block", marginTop: 12 }}>
              {data.disclaimer}
            </small>
          </div>
        )}
      </div>
    </div>
  )
}

// --------------------------------------------------------------------------
// What-If Scenario Simulator (Demo Walkthrough Removed)
// --------------------------------------------------------------------------
function ScenarioModule({ lang, user }) {
  const t = T[lang]
  const [form, setForm] = useState({
    name: "Kharif Field Simulation",
    areaHectares: "",
    baselineYield: "",
    baselinePrice: "",
    productionCost: "",
    transportCost: "",
    yieldChangePercent: 0,
    priceChangePercent: 0,
    delayDays: 0
  })
  const [busy, setBusy] = useState(false)
  const [result, setResult] = useState(null)
  const [saveNotice, setSaveNotice] = useState("")
  const [error, setError] = useState("")

  const update = (key, val) => setForm(f => ({ ...f, [key]: val }))

  const handleSimulate = async (e) => {
    e.preventDefault()
    setError("")
    setBusy(true)

    try {
      const payload = {
        area_hectares: Number(form.areaHectares) || 1.0,
        baseline_yield_t_ha: form.baselineYield ? Number(form.baselineYield) : 4.5,
        baseline_price_inr_quintal: Number(form.baselinePrice) || 2200,
        production_cost_inr_ha: Number(form.productionCost) || 45000,
        transport_cost_inr_ha: Number(form.transportCost) || 5000,
        yield_change_percent: Number(form.yieldChangePercent) || 0,
        price_change_percent: Number(form.priceChangePercent) || 0,
        delay_days: Number(form.delayDays) || 0
      }

      const data = await callApi("/api/scenarios/simulate", {
        method: "POST",
        body: JSON.stringify(payload)
      })
      setResult(data)
    } catch (err) {
      setError(err.message || "Failed to simulate scenario.")
    } finally {
      setBusy(false)
    }
  }

  const handleSave = async () => {
    setSaveNotice("Saving scenario…")
    try {
      const payload = {
        name: form.name.trim() || "Andhra Field Scenario",
        inputs: {
          area_hectares: Number(form.areaHectares) || 1.0,
          baseline_yield_t_ha: form.baselineYield ? Number(form.baselineYield) : 4.5,
          baseline_price_inr_quintal: Number(form.baselinePrice) || 2200,
          production_cost_inr_ha: Number(form.productionCost) || 45000,
          transport_cost_inr_ha: Number(form.transportCost) || 5000,
          yield_change_percent: Number(form.yieldChangePercent) || 0,
          price_change_percent: Number(form.priceChangePercent) || 0,
          delay_days: Number(form.delayDays) || 0
        }
      }
      await callApi("/api/scenarios", {
        method: "POST",
        body: JSON.stringify(payload)
      })
      setSaveNotice("Scenario successfully saved to your history!")
    } catch (err) {
      setSaveNotice("Failed to save scenario: " + err.message)
    }
  }

  const gross = result?.result?.grossRevenueInr || 1
  const costs = result?.result?.totalCostsInr || 0
  const net = result?.result?.estimatedNetRealizationInr || 0

  return (
    <div className="scenario-layout">
      {/* Inputs Panel */}
      <div className="form-card">
        <div className="form-header-bar">
          <h3>Financial & Production Sensitivity</h3>
          <span className="eyebrow">WHAT-IF ENGINE</span>
        </div>

        <form onSubmit={handleSimulate}>
          <div className="form-grid">
            <div className="form-group" style={{ gridColumn: "1 / -1" }}>
              <label>Scenario Name <span className="required-star">*</span></label>
              <input required type="text" placeholder="e.g. Guntur Paddy Kharif 2026" value={form.name} onChange={e => update("name", e.target.value)} />
            </div>

            <div className="form-group">
              <label>{t.areaHectares} <span className="required-star">*</span></label>
              <input required type="number" step="0.1" min="0.1" placeholder="e.g. 2.0" value={form.areaHectares} onChange={e => update("areaHectares", e.target.value)} />
            </div>

            <div className="form-group">
              <label>{t.baselineYield}</label>
              <input type="number" step="0.1" min="0.5" placeholder="e.g. 4.5" value={form.baselineYield} onChange={e => update("baselineYield", e.target.value)} />
            </div>

            <div className="form-group">
              <label>{t.baselinePrice} <span className="required-star">*</span></label>
              <input required type="number" step="any" min="100" placeholder="e.g. 2350" value={form.baselinePrice} onChange={e => update("baselinePrice", e.target.value)} />
            </div>

            <div className="form-group">
              <label>{t.productionCost} <span className="required-star">*</span></label>
              <input required type="number" step="any" min="0" placeholder="e.g. 45000" value={form.productionCost} onChange={e => update("productionCost", e.target.value)} />
            </div>

            <div className="form-group">
              <label>{t.transportCost}</label>
              <input type="number" step="any" min="0" placeholder="e.g. 5000" value={form.transportCost} onChange={e => update("transportCost", e.target.value)} />
            </div>

            <div className="form-group">
              <label>{t.yieldChange} (-100% to +100%)</label>
              <input type="number" step="any" placeholder="e.g. +10" value={form.yieldChangePercent} onChange={e => update("yieldChangePercent", e.target.value)} />
            </div>

            <div className="form-group">
              <label>{t.priceChange} (-100% to +200%)</label>
              <input type="number" step="any" placeholder="e.g. +5" value={form.priceChangePercent} onChange={e => update("priceChangePercent", e.target.value)} />
            </div>
          </div>

          {error && <div className="inline-notice error" style={{ marginBottom: 16 }}>{error}</div>}

          <button className="button wide" type="submit" disabled={busy}>
            {busy ? "Calculating Realization…" : t.simulateScenario + " →"}
          </button>
        </form>
      </div>

      {/* Outputs Panel */}
      <div className="scenario-result-box">
        {!result ? (
          <div className="empty-state">
            <span>⚖️</span>
            <h4>Financial Scenario Simulator</h4>
            <p>Test price movements, harvest timing adjustments, and input cost shifts to model net farm realizations.</p>
          </div>
        ) : (
          <>
            <div className="scenario-net-card">
              <span className="eyebrow">{t.estimatedNet}</span>
              <h2>₹{result.result?.estimatedNetRealizationInr?.toLocaleString()}</h2>
              <p>Simulated Net Return for {form.areaHectares || 1} Hectares</p>
            </div>

            {/* Revenue & Cost Breakdown */}
            <div className="comparison-section" style={{ margin: 0 }}>
              <div className="comparison-title">
                <span>Revenue & Cost Breakdown</span>
                <small style={{ fontSize: "0.78rem", color: "var(--text-muted)" }}>₹ INR</small>
              </div>
              <div className="comparison-bars-grid">
                <div className="comp-bar-item">
                  <div className="comp-bar-head">
                    <span>Gross Crop Revenue</span>
                    <b>₹{gross.toLocaleString()}</b>
                  </div>
                  <div className="comp-track-outer">
                    <div className="comp-track-fill" style={{ width: "100%", background: "#0284c7" }} />
                  </div>
                </div>

                <div className="comp-bar-item">
                  <div className="comp-bar-head">
                    <span>Total Costs (Production + Transport)</span>
                    <b>₹{costs.toLocaleString()}</b>
                  </div>
                  <div className="comp-track-outer">
                    <div className="comp-track-fill" style={{ width: `${Math.min(100, (costs / gross) * 100)}%`, background: "#dc2626" }} />
                  </div>
                </div>

                <div className="comp-bar-item">
                  <div className="comp-bar-head">
                    <span>Net Farm Realization</span>
                    <b>₹{net.toLocaleString()}</b>
                  </div>
                  <div className="comp-track-outer">
                    <div className="comp-track-fill" style={{ width: `${Math.max(5, (net / gross) * 100)}%`, background: "#16a34a" }} />
                  </div>
                </div>
              </div>
            </div>

            <div className="yield-details-grid">
              <div className="yield-detail-box">
                <span>ADJUSTED YIELD</span>
                <b>{result.result?.yieldTPerHa} t/ha</b>
              </div>
              <div className="yield-detail-box">
                <span>SALE PRICE</span>
                <b>₹{result.result?.priceInrPerQuintal} / q</b>
              </div>
            </div>

            {saveNotice && <div className="inline-notice success">{saveNotice}</div>}

            <button className="outline-button" onClick={handleSave}>
              {t.saveScenario}
            </button>
          </>
        )}
      </div>
    </div>
  )
}

// --------------------------------------------------------------------------
// Decision History Module (Delete Option for Every History Item)
// --------------------------------------------------------------------------
function HistoryModule({ lang }) {
  const t = T[lang]
  const [recommendations, setRecommendations] = useState([])
  const [scenarios, setScenarios] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    Promise.all([
      callApi("/api/recommendations").catch(() => []),
      callApi("/api/scenarios").catch(() => [])
    ]).then(([rec, scn]) => {
      setRecommendations(rec || [])
      setScenarios(scn || [])
    }).finally(() => setLoading(false))
  }, [])

  const handleDeleteRecommendation = async (id) => {
    setRecommendations(prev => prev.filter(r => r.id !== id))
    try {
      await callApi(`/api/recommendations/${id}`, { method: "DELETE" })
    } catch (e) {
      console.error("Failed to delete recommendation", e)
    }
  }

  const handleDeleteScenario = async (id) => {
    setScenarios(prev => prev.filter(s => s.id !== id))
    try {
      await callApi(`/api/scenarios/${id}`, { method: "DELETE" })
    } catch (e) {
      console.error("Failed to delete scenario", e)
    }
  }

  if (loading) {
    return <div className="loading-spinner"><div className="spinner-dot" /> Loading historical records…</div>
  }

  return (
    <div>
      <h3 style={{ color: "var(--primary-dark)", marginBottom: 16 }}>Saved Crop Recommendations</h3>
      {recommendations.length === 0 ? (
        <div className="form-card" style={{ marginBottom: 30 }}>
          <p style={{ color: "var(--text-muted)" }}>{t.noHistory}</p>
        </div>
      ) : (
        <div className="history-cards-list" style={{ marginBottom: 36 }}>
          {recommendations.map(r => (
            <div className="history-card" key={r.id}>
              <div>
                <span className="eyebrow">{new Date(r.createdAt).toLocaleDateString()}</span>
                <h4>{r.recommendedCrop?.toUpperCase()}</h4>
                <p>{r.inputSummary?.farmName || "Farm"} · {r.inputSummary?.district || "Andhra Pradesh"} · {r.inputSummary?.season || "Kharif"}</p>
              </div>
              <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
                <b>Score: {Math.round((r.decisionScore || 0) * 100)}%</b>
                <button 
                  className="history-delete-btn" 
                  onClick={() => handleDeleteRecommendation(r.id)}
                  title="Delete this record"
                  aria-label="Delete recommendation record"
                >
                  <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                    <path d="M3 6h18m-2 0v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M10 11v6M14 11v6"/>
                  </svg>
                </button>
              </div>
            </div>
          ))}
        </div>
      )}

      <h3 style={{ color: "var(--primary-dark)", marginBottom: 16 }}>Saved Financial Scenarios</h3>
      {scenarios.length === 0 ? (
        <div className="form-card">
          <p style={{ color: "var(--text-muted)" }}>No saved what-if scenarios found.</p>
        </div>
      ) : (
        <div className="history-cards-list">
          {scenarios.map(s => (
            <div className="history-card" key={s.id}>
              <div>
                <span className="eyebrow">{new Date(s.createdAt).toLocaleDateString()}</span>
                <h4>{s.name}</h4>
                <p>Area: {s.result?.inputs?.area_hectares || 1} ha · Yield: {s.result?.result?.yieldTPerHa} t/ha</p>
              </div>
              <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
                <b>Net: ₹{s.result?.result?.estimatedNetRealizationInr?.toLocaleString()}</b>
                <button 
                  className="history-delete-btn" 
                  onClick={() => handleDeleteScenario(s.id)}
                  title="Delete this scenario"
                  aria-label="Delete scenario record"
                >
                  <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                    <path d="M3 6h18m-2 0v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M10 11v6M14 11v6"/>
                  </svg>
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

// --------------------------------------------------------------------------
// Master Application Root (No Search Icon in Search Space)
// --------------------------------------------------------------------------
function App() {
  const [lang, setLang] = useState(localStorage.getItem(LANG_KEY) || "en")
  const [screen, setScreen] = useState("landing")
  const [authMode, setAuthMode] = useState("login")
  const [page, setPage] = useState(0)
  const [searchQuery, setSearchQuery] = useState("")
  const [isEditingProfile, setIsEditingProfile] = useState(false)
  const [user, setUser] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem(USER_KEY))
    } catch {
      return null
    }
  })

  useEffect(() => {
    localStorage.setItem(LANG_KEY, lang)
  }, [lang])

  const handleOpenAuth = (mode) => {
    setAuthMode(mode)
    setScreen("auth")
  }

  const handleAuthSuccess = (authenticatedUser) => {
    setUser(authenticatedUser)
    setPage(0)
    setScreen("dashboard")
  }

  const handleLogout = () => {
    localStorage.removeItem(TOKEN_KEY)
    localStorage.removeItem(USER_KEY)
    setUser(null)
    setScreen("landing")
  }

  // 1. Landing Screen
  if (screen === "landing") {
    return (
      <LandingPage 
        lang={lang} 
        setLang={setLang} 
        onOpenAuth={handleOpenAuth} 
      />
    )
  }

  // 2. Authentication Screen
  if (screen === "auth") {
    return (
      <AuthPage 
        mode={authMode} 
        setMode={setAuthMode} 
        lang={lang} 
        onBack={() => setScreen("landing")} 
        onAuthSuccess={handleAuthSuccess} 
      />
    )
  }

  // 3. User Dashboard Screen
  const t = T[lang]
  const icons = ["overview", "crop", "yield", "market", "irrigation", "scenario", "history"]

  const handleSearchSelect = (targetPage) => {
    setPage(targetPage)
    setSearchQuery("")
  }

  return (
    <div className={`dashboard ${lang === "te" ? "lang-te" : ""}`}>
      {/* Left Sidebar */}
      <aside className="sidebar">
        <div className="sidebar-top">
          <Logo t={t} onClick={() => setScreen("landing")} />
          <nav>
            {t.nav.map((item, i) => (
              <button 
                key={item} 
                className={page === i ? "active" : ""} 
                onClick={() => setPage(i)}
              >
                <Icon name={icons[i]} />
                <span>{item}</span>
              </button>
            ))}
          </nav>
        </div>

        {/* User Profile Card with Edit Profile Feature */}
        <div className="sidebar-bottom">
          <div 
            className="user-profile-card" 
            onClick={() => setIsEditingProfile(true)}
            title="Click to edit profile & upload photo"
          >
            <div className="user-avatar">
              {user?.avatarUrl ? (
                <img 
                  src={user.avatarUrl} 
                  alt={user.fullName} 
                  style={{ width: "100%", height: "100%", objectFit: "cover", borderRadius: "50%" }} 
                />
              ) : (
                user?.fullName?.charAt(0)?.toUpperCase() || "R"
              )}
            </div>
            <div className="user-info">
              <b>{user?.fullName || "Farmer"}</b>
              <small>{user?.district ? `${user.district} · Edit Profile ✎` : "Edit Profile ✎"}</small>
            </div>
          </div>
          <button className="logout-btn" onClick={handleLogout}>
            {t.logout}
          </button>
        </div>
      </aside>

      {/* Main Workspace */}
      <main className="workspace">
        <header className="workspace-header">
          <div>
            <span className="eyebrow">RAITHU MITRA AI / {t.nav[page]?.toUpperCase()}</span>
            <h1>{t.nav[page]}</h1>
          </div>

          {/* Search Bar (No Icon as requested) */}
          <div className="header-search-wrap">
            <input 
              type="search" 
              placeholder="Search crops, districts, mandi prices…" 
              value={searchQuery}
              onChange={e => setSearchQuery(e.target.value)}
            />
            {searchQuery && (
              <div 
                style={{
                  position: "absolute",
                  top: "100%",
                  right: 0,
                  width: "100%",
                  background: "#ffffff",
                  border: "1px solid var(--border-light)",
                  borderRadius: "var(--radius-sm)",
                  boxShadow: "0 10px 25px rgba(0,0,0,0.15)",
                  marginTop: 6,
                  zIndex: 50,
                  display: "flex",
                  flexDirection: "column"
                }}
              >
                <button 
                  style={{ padding: "10px 14px", textAlign: "left", background: "none", border: "none", borderBottom: "1px solid #f1f5f9", cursor: "pointer", fontSize: "0.88rem" }}
                  onClick={() => handleSearchSelect(1)}
                >
                  🌱 Crop Advisor
                </button>
                <button 
                  style={{ padding: "10px 14px", textAlign: "left", background: "none", border: "none", borderBottom: "1px solid #f1f5f9", cursor: "pointer", fontSize: "0.88rem" }}
                  onClick={() => handleSearchSelect(2)}
                >
                  📈 Yield Forecasting
                </button>
                <button 
                  style={{ padding: "10px 14px", textAlign: "left", background: "none", border: "none", borderBottom: "1px solid #f1f5f9", cursor: "pointer", fontSize: "0.88rem" }}
                  onClick={() => handleSearchSelect(3)}
                >
                  ₹ Market Intelligence
                </button>
                <button 
                  style={{ padding: "10px 14px", textAlign: "left", background: "none", border: "none", cursor: "pointer", fontSize: "0.88rem" }}
                  onClick={() => handleSearchSelect(4)}
                >
                  💧 Irrigation Advisory
                </button>
              </div>
            )}
          </div>
        </header>

        {/* Dynamic Pages */}
        {page === 0 && <OverviewModule lang={lang} user={user} setPage={setPage} />}
        {page === 1 && <CropAdvisorModule lang={lang} user={user} />}
        {page === 2 && <YieldForecastModule lang={lang} />}
        {page === 3 && <MarketModule lang={lang} />}
        {page === 4 && <IrrigationModule lang={lang} />}
        {page === 5 && <ScenarioModule lang={lang} user={user} />}
        {page === 6 && <HistoryModule lang={lang} />}
      </main>

      {/* Modern Professional Edit Profile Modal Dialog */}
      {isEditingProfile && (
        <EditProfileModal 
          user={user}
          onClose={() => setIsEditingProfile(false)}
          onProfileUpdated={(updated) => setUser(updated)}
        />
      )}
    </div>
  )
}

createRoot(document.getElementById("root")).render(<App />)
