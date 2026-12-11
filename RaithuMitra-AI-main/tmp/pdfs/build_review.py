from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "output" / "pdf" / "GreenFieldAI_Review_Guide.pdf"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
GREEN, DARK, MINT, PALE, INK, MUTED, LINE = [colors.HexColor(v) for v in ("#1F8757", "#163B2C", "#E9F6E9", "#F7FBF4", "#294837", "#5E7566", "#CAE0CD")]
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Kicker", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8, leading=11, textColor=GREEN, spaceAfter=8))
styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=35, leading=39, textColor=DARK, spaceAfter=12))
styles.add(ParagraphStyle(name="Deck", parent=styles["Normal"], fontSize=13, leading=20, textColor=MUTED, spaceAfter=12))
styles.add(ParagraphStyle(name="H1x", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=23, leading=28, textColor=DARK, spaceBefore=3, spaceAfter=13))
styles.add(ParagraphStyle(name="H2x", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=14, leading=18, textColor=DARK, spaceBefore=12, spaceAfter=7))
styles.add(ParagraphStyle(name="Bodyx", parent=styles["BodyText"], fontSize=9.5, leading=15, textColor=INK, spaceAfter=7))
styles.add(ParagraphStyle(name="Small", parent=styles["BodyText"], fontSize=8, leading=11, textColor=MUTED))
styles.add(ParagraphStyle(name="Callout", parent=styles["BodyText"], fontSize=10, leading=16, textColor=DARK, backColor=MINT, borderColor=LINE, borderWidth=.5, borderPadding=11, spaceBefore=6, spaceAfter=12))

def P(text, style="Bodyx"):
    return Paragraph(text, styles[style])

def table(rows, widths):
    data = [[P(cell, "Small") for cell in row] for row in rows]
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), MINT), ("TEXTCOLOR", (0, 0), (-1, 0), DARK), ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"), ("GRID", (0, 0), (-1, -1), .35, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    story.extend([t, Spacer(1, 10)])

def section(title, kicker):
    story.extend([P(kicker, "Kicker"), P(title, "H1x")])

def footer(canvas, doc):
    canvas.saveState(); canvas.setStrokeColor(LINE); canvas.line(18 * mm, 14 * mm, 192 * mm, 14 * mm); canvas.setFont("Helvetica", 7.5); canvas.setFillColor(MUTED); canvas.drawString(18 * mm, 9 * mm, "GREENFIELD AI - Crop Recommendation System Review Guide"); canvas.drawRightString(192 * mm, 9 * mm, f"Page {doc.page}"); canvas.restoreState()

doc = SimpleDocTemplate(str(OUTPUT), pagesize=A4, rightMargin=18 * mm, leftMargin=18 * mm, topMargin=18 * mm, bottomMargin=22 * mm, title="GreenField AI Review Guide", author="GreenField AI")
story = []
story += [Spacer(1, 38 * mm), P("GREENFIELD AI", "Kicker"), P("Crop Recommendation System", "CoverTitle"), P("Complete working flow, technology review and source-code guide", "Deck"), Spacer(1, 10)]
cover = Table([[P("<b>Purpose</b><br/>A concise review document for project demonstration, viva preparation and implementation walkthrough."), P("<b>Scope</b><br/>React frontend, Spring Boot API, FastAPI ML service, MySQL persistence and Andhra Pradesh mandi context.")]], colWidths=[78 * mm, 78 * mm])
cover.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), PALE), ("BOX", (0, 0), (-1, -1), .6, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 12), ("TOPPADDING", (0, 0), (-1, -1), 12), ("BOTTOMPADDING", (0, 0), (-1, -1), 12)]))
story += [cover, Spacer(1, 15), P("This system helps a farmer enter field observations and receive an explainable crop recommendation. It combines a trained classification ensemble with agronomic compatibility checks, historical climate information and matching records from the bundled Andhra Pradesh mandi dataset.", "Callout"), Spacer(1, 64 * mm), P("Prepared for project review", "Small"), PageBreak()]

section("1. Complete working flow", "END-TO-END OVERVIEW")
story.append(P("The application is organised as three services. The browser never calls the ML model directly; the Spring Boot API acts as the secure boundary between the user experience, data storage and Python inference service."))
table([["Step", "What happens", "Service responsible"], ["1. Start", "A visitor chooses Guest, Login or Register from the landing page.", "React frontend"], ["2. Field input", "The farmer enters district, season, N, P, K, soil pH, moisture, temperature, humidity, rainfall and coordinates.", "React frontend"], ["3. Validation", "The API validates required values and allowed numeric ranges before any model request.", "Spring Boot API"], ["4. Inference", "The API sends the validated payload to FastAPI. The ML service ranks crop classes and applies agronomy rules.", "FastAPI ML service"], ["5. Context", "The ML service matches the recommended crop and district against the supplied Andhra Pradesh mandi CSV when possible.", "Python market adapter"], ["6. Result", "The API returns crop choice, probability, agronomic reasons, warning notes and market context. Guest results are not saved.", "Spring Boot API -> React"], ["7. Save", "For an authenticated user, the API stores the request and result JSON in MySQL so it appears in decision history.", "Spring Boot + MySQL"]], [23 * mm, 105 * mm, 43 * mm])
story += [P("Guest mode is intentionally limited: it can run a full recommendation but has no profile panel and no saved-decision section. A signed-in farmer can keep a decision history.", "Callout"), PageBreak()]

section("2. Architecture and API responsibilities", "SYSTEM DESIGN")
story.append(P("<b>Browser (React)</b> -> <b>Spring Boot API on port 9292</b> -> <b>FastAPI ML service on port 8000</b> -> <b>model artifacts and local datasets</b>. MySQL is connected only to Spring Boot for users, farms and saved recommendations."))
table([["Area", "Responsibility", "Key implementation"], ["Identity", "Registration, login, password hashing and signed tokens.", "Spring Security, BCrypt password encoder, JWT"], ["Recommendation", "Accepts a valid field request, proxies it to ML and saves signed-in results.", "RecommendationController and MlGateway"], ["Weather", "Provides optional public forecast enrichment when coordinates are supplied.", "Weather endpoint / controller boundary"], ["Market", "Reads the bundled historical mandi CSV and returns only matching observations.", "ml-service/app/market.py"], ["Explainability", "Returns local feature-direction information for the selected crop.", "ml-service/app/explainability.py"]], [30 * mm, 76 * mm, 65 * mm])
story.append(P("Important API routes", "H2x"))
table([["Method", "Route", "Use"], ["POST", "/api/auth/register", "Creates a new farmer account. Duplicate email is rejected safely, and the UI guides the person to sign in."], ["POST", "/api/auth/login", "Returns a JWT access token and the user profile."], ["POST", "/api/recommendations", "Runs a guest or authenticated crop recommendation."], ["GET", "/api/recommendations", "Returns saved recommendation history for the authenticated user."], ["GET", "/api/weather", "Optional weather lookup used by the field form."], ["POST", "/predict/recommendation", "Internal FastAPI endpoint used by Spring Boot to calculate the final result."]], [20 * mm, 55 * mm, 96 * mm])
story.append(PageBreak())

section("3. Frontend review", "REACT + VITE")
story.append(P("The frontend is a React single-page application built with Vite. It uses JavaScript components, CSS variables, CSS transforms and requestAnimationFrame-friendly effects for responsive interactions without a large animation dependency."))
table([["Technology", "Why it is used", "Where to review"], ["React", "Renders the landing, authentication, overview, field-check, history and data-guide views from component state.", "frontend/crop-advisor-ui/src/main.jsx"], ["Vite", "Local development server and production build tool for the React client.", "frontend/crop-advisor-ui/package.json"], ["CSS", "Light agricultural visual system, responsive layouts, animated marquee, hover glow, tilt and scroll reveal effects.", "frontend/crop-advisor-ui/src/modern.css and light-theme.css"], ["Fetch API", "Sends JSON requests to Spring Boot and attaches the JWT when a user is signed in.", "api helper in main.jsx"], ["Local storage", "Keeps the current browser session token and guest state between page refreshes.", "ModernApp session state"]], [31 * mm, 80 * mm, 60 * mm])
story.append(P("User-interface behavior", "H2x")); story.append(P("The landing page has a header, hero, automated agricultural imagery, feature section, three-step process section and footer. The overview has only one smooth marquee. The field check has no empty-result placeholder: the result panel is rendered only after a successful response. The district field supports type-to-search through a datalist containing all current Andhra Pradesh districts.")); story.append(PageBreak())

section("4. Backend review", "SPRING BOOT + MYSQL")
story.append(P("The backend is a Java 21 Spring Boot application. It is responsible for authentication, request validation, persistence, secure access checks and connecting the browser to the separate Python service."))
table([["Technology", "Role in this project"], ["Spring Boot 3.4", "REST API, configuration and application startup."], ["Spring Web", "HTTP controllers for auth, recommendations, farms, weather and system status."], ["Spring Validation", "Rejects invalid or out-of-range field values before the ML service is called."], ["Spring Data JPA", "Maps users, farms and recommendation records to MySQL."], ["Spring Security + JJWT", "Protects authenticated routes and issues JWT access tokens."], ["MySQL Connector/J", "Runtime database connector."]], [50 * mm, 121 * mm])
story.append(P("The registration HTTP 409 shown in the earlier UI is not a model failure. It means an account with that email already exists. The updated frontend catches that specific response and changes to Sign in mode with a useful message, while the backend continues to prevent duplicate accounts.", "Callout"))
story.append(P("Key backend source folders", "H2x")); story.append(P("Open <b>backend/crop-advisor-api</b> as a Maven project in IntelliJ IDEA, Spring Tool Suite or Eclipse. Java controllers and entities are in <b>src/main/java/com/cropadvisor/api</b>; application configuration is in <b>src/main/resources/application.yml</b>.")); story.append(PageBreak())

section("5. Machine learning review", "PYTHON + FASTAPI + SCIKIT-LEARN")
story.append(P("The ML layer is a Python FastAPI service. It trains or loads a persisted crop-classification ensemble, returns the top crop candidates, applies agronomic rule checks and builds a local explanation for the selected result."))
table([["Model / method", "Implementation detail", "Purpose"], ["Decision Tree", "DecisionTreeClassifier with max_depth=15 and random_state=42.", "Learns non-linear crop decision boundaries."], ["Random Forest", "RandomForestClassifier with 220 trees, random_state=42 and parallel workers.", "Reduces variance through bagged decision trees."], ["Extra Trees", "ExtraTreesClassifier with 220 trees, random_state=42 and parallel workers.", "Adds randomized split selection for a diverse ensemble."], ["Soft Voting ensemble", "VotingClassifier combines probability outputs from the three classifiers.", "Produces the final crop-class probability ranking."], ["Train/test split", "80/20 stratified split with random_state=42; accuracy and macro F1 are stored with model metadata.", "Keeps label proportions balanced during evaluation."]], [40 * mm, 78 * mm, 53 * mm])
story.append(P("Input features used by the classifier: N, P, K, temperature, humidity, pH and rainfall. Soil moisture, district, season and optional forecast rainfall are used by the wider recommendation and agronomy workflow. A model probability is a learned class likelihood, not a guaranteed yield, suitability or future market price.", "Callout"))
story.append(P("Key ML source folders", "H2x")); story.append(P("Open <b>ml-service</b> in VS Code or PyCharm. The FastAPI entry point is <b>app/main.py</b>; ensemble training and loading is <b>app/model_store.py</b>; recommendation composition is <b>app/engine.py</b>; agronomy rules are <b>app/agronomy.py</b>; mandi CSV matching is <b>app/market.py</b>; retraining command is <b>training/train_crop_model.py</b>.")); story.append(PageBreak())

section("6. Data, run guide and review answers", "PROJECT DEMONSTRATION")
table([["Data asset", "How it is used"], ["data/raw/Crop_recommendation.csv", "Training data for the crop-classification ensemble."], ["data/raw/Andhra_Pradesh_Last_2_Year.csv", "Bundled historical mandi observations. A result is returned only when commodity and district records match."], ["data/raw/soil and data/raw/climate", "Project reference datasets for soil and historical climate processing."], ["ml-service/artifacts", "Saved joblib ensemble and metadata, generated when no existing artifact is available."]], [60 * mm, 111 * mm])
story.append(P("How to open each codebase", "H2x"))
table([["What you want to inspect", "Tool", "Folder to open"], ["Frontend UI", "VS Code", "D:/Projects/CropRecommendationSystem/frontend/crop-advisor-ui"], ["Backend API", "Spring Tool Suite, IntelliJ IDEA or Eclipse", "D:/Projects/CropRecommendationSystem/backend/crop-advisor-api"], ["ML Python service", "VS Code or PyCharm", "D:/Projects/CropRecommendationSystem/ml-service"], ["Datasets and documentation", "VS Code / File Explorer", "D:/Projects/CropRecommendationSystem/data and docs"]], [50 * mm, 48 * mm, 73 * mm])
story.append(P("Suggested review demonstration", "H2x")); story.append(P("1. Open localhost:5173 and choose Guest. 2. Show that the guest sidebar has no profile or saved decisions. 3. Open Field check, select a district and enter real or demo field values. 4. Submit Discover my best crop. 5. Explain the crop, probability, agronomy reasons and mandi observation. 6. Create or sign into an account and repeat the request to demonstrate saved history. 7. Open model_store.py and explain the soft-voting ensemble."))
story.append(P("What makes it end-to-end?", "H2x")); story.append(P("A real browser form calls a Java API, the Java API validates and calls a running Python inference service, the Python service loads a trained model and local market data, and authenticated results are written to a relational database. Each layer has a distinct responsibility and communicates through HTTP or persisted artifacts."))
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUTPUT)
