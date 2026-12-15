
import os
from datetime import datetime
from flask import Flask, request, jsonify, render_template_string, send_from_directory
from research_agent import conduct_research

app = Flask(__name__)

REPORT_DIR = "research_reports"
os.makedirs(REPORT_DIR, exist_ok=True)

HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ResearchAI | Intelligence Workspace</title>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
<style>
:root {
    --navy:#17233f;
    --muted:#8792a8;
    --blue:#5965e9;
    --border:#e9edf4;
    --bg:#f7f8fc;
}
* {box-sizing:border-box;margin:0;padding:0}
body {
    font-family:'DM Sans',sans-serif;
    background:var(--bg);
    color:#202b43;
}
button,textarea {font:inherit}
.app {display:flex;min-height:100vh}
.sidebar {
    width:250px;background:#fff;border-right:1px solid var(--border);
    padding:29px 20px;display:flex;flex-direction:column;
    position:fixed;inset:0 auto 0 0;z-index:5;
}
.brand {display:flex;align-items:center;gap:12px;margin-bottom:54px;padding-left:5px}
.brand-icon {
    width:43px;height:43px;border-radius:14px;
    display:grid;place-items:center;color:white;font-size:20px;
    background:linear-gradient(135deg,#5865e9,#8c68ed);
    box-shadow:0 7px 18px #6972df45;
}
.brand h2 {font:800 21px Manrope}
.brand h2 span {color:#6971e9}
.brand small {font-size:9px;letter-spacing:1.4px;color:#9aa3b5}
.nav-label {font-size:10px;letter-spacing:1.5px;color:#a0a9b9;font-weight:800;margin:0 0 14px 10px}
.nav a {
    display:flex;align-items:center;gap:13px;text-decoration:none;
    color:#77839a;padding:13px 14px;border-radius:11px;
    margin-bottom:6px;font-size:13px;font-weight:600;transition:.2s;
}
.nav a:hover,.nav a.active {background:#f0f1ff;color:#5965e9}
.nav a i {width:19px;text-align:center}
.sidebar-bottom {margin-top:auto}
.engine {
    background:#f7f8fc;border:1px solid var(--border);
    border-radius:13px;padding:14px;display:flex;gap:11px;align-items:center;
}
.dot {width:9px;height:9px;background:#20bf83;border-radius:50%;box-shadow:0 0 0 4px #20bf831c}
.engine strong {font-size:12px;display:block}
.engine small {font-size:10px;color:var(--muted)}
.profile {display:flex;align-items:center;gap:10px;padding:20px 2px 0;margin-top:17px;border-top:1px solid var(--border)}
.avatar {width:37px;height:37px;border-radius:12px;background:#e9eaff;color:#5965e9;display:grid;place-items:center;font-weight:800;font-size:12px}
.profile strong {font-size:11px;display:block}
.profile small {font-size:10px;color:var(--muted)}
.main {margin-left:250px;width:calc(100% - 250px);padding:32px 4.2%;max-width:1700px}
.topbar {display:flex;justify-content:space-between;align-items:center;margin-bottom:28px}
.crumb {font-size:11px;color:#9ba5b7;margin-bottom:7px}
.crumb span {padding:0 7px}
h1 {font:800 26px Manrope;color:var(--navy)}
.top-right {display:flex;align-items:center;gap:13px}
.online {font-size:11px;background:#eaf8f1;color:#159967;padding:9px 13px;border-radius:20px;font-weight:700}
.hero {
    background:linear-gradient(112deg,#202d50 0%,#384c83 55%,#6266d9 100%);
    border-radius:20px;padding:39px 42px;color:white;
    position:relative;overflow:hidden;min-height:245px;
    display:flex;align-items:center;justify-content:space-between;
    box-shadow:0 13px 35px #273a6822;
}
.hero:after {
    content:"";position:absolute;width:340px;height:340px;
    border:1px solid #ffffff20;border-radius:50%;right:3%;top:-115px;
    box-shadow:0 0 0 35px #ffffff09,0 0 0 75px #ffffff07;
}
.hero-content {position:relative;z-index:2;max-width:580px}
.eyebrow {font-size:10px;letter-spacing:2px;color:#c6ceff;font-weight:800;margin-bottom:17px}
.hero h2 {font:800 clamp(25px,3vw,35px) Manrope;line-height:1.25;margin-bottom:12px}
.hero h2 span {color:#bfc5ff}
.hero p {font-size:13px;line-height:1.8;color:#d4dcf2;max-width:510px}
.primary {
    display:inline-flex;align-items:center;gap:10px;margin-top:22px;
    background:white;color:#344477;text-decoration:none;
    border-radius:9px;padding:12px 17px;font-size:12px;font-weight:800;
}
.hero-art {position:relative;z-index:2;width:190px;height:165px;display:grid;place-items:center}
.atom {font-size:76px;color:#dce2ff;filter:drop-shadow(0 0 24px #ffffff75)}
.art-ring {position:absolute;border:1px solid #ffffff55;border-radius:50%;width:145px;height:145px;transform:rotateX(65deg)}
.art-ring.two {transform:rotateY(65deg)}
.stats {display:grid;grid-template-columns:repeat(3,1fr);gap:17px;margin:22px 0 36px}
.stat {
    background:#fff;border:1px solid var(--border);border-radius:14px;
    padding:19px 21px;box-shadow:0 3px 12px #24365a06;
}
.stat-top {display:flex;align-items:center;justify-content:space-between;color:#8993a7;font-size:12px;font-weight:600}
.stat-icon {width:37px;height:37px;border-radius:11px;display:grid;place-items:center}
.purple {background:#efedff;color:#7668e8}
.blue {background:#e9f3ff;color:#438cdb}
.green {background:#e9f8f1;color:#1aab79}
.stat h3 {font:800 25px Manrope;color:var(--navy);margin:12px 0 3px}
.stat small {color:#a1aabb;font-size:10px}
.section-head {display:flex;justify-content:space-between;align-items:end;margin-bottom:17px}
.kicker {font-size:9px;letter-spacing:1.8px;color:#7a79e7;font-weight:800;margin-bottom:7px}
.section-head h2 {font:800 21px Manrope;color:var(--navy)}
.section-head p {font-size:12px;color:#919caf;margin-top:5px}
.powered {font-size:10px;color:#747de2;background:#efefff;padding:8px 12px;border-radius:20px}
.panel {background:#fff;border:1px solid var(--border);border-radius:16px;padding:25px;margin-bottom:30px}
.panel-title {display:flex;align-items:center;gap:12px;margin-bottom:23px}
.panel-icon {width:40px;height:40px;border-radius:12px;background:#f0efff;color:#6d69e8;display:grid;place-items:center}
.panel-title h3 {font:700 14px Manrope}
.panel-title p {font-size:11px;color:#9aa4b5;margin-top:4px}
label {display:block;font-size:10px;letter-spacing:1px;font-weight:800;color:#6f7a91;margin-bottom:10px}
textarea {
    width:100%;height:112px;resize:vertical;border:1px solid #e4e8f0;
    border-radius:11px;padding:15px;font-size:13px;color:#26334d;
    outline:none;background:#fcfcfe;transition:.2s;
}
textarea:focus {border-color:#7779e9;box-shadow:0 0 0 3px #7779e91a}
textarea::placeholder {color:#b0b8c6}
.form-footer {display:flex;justify-content:space-between;align-items:center;margin-top:15px;gap:12px}
.hint {font-size:10px;color:#a1aaba}
.generate {
    border:0;border-radius:9px;background:linear-gradient(110deg,#5966e9,#8270ed);
    color:#fff;padding:12px 18px;font-weight:700;font-size:11px;cursor:pointer;
    box-shadow:0 5px 15px #666be638;transition:.2s;
}
.generate:hover {transform:translateY(-2px);box-shadow:0 8px 19px #666be64d}
.generate:disabled {opacity:.6;cursor:wait;transform:none}
.loading,.error {margin-top:17px;padding:15px;border-radius:10px;font-size:12px}
.loading {background:#f1f2ff;color:#5b62c9}
.error {background:#fff0f0;color:#c04444}
.result {background:#fff;border:1px solid var(--border);border-radius:16px;padding:25px;margin:0 0 32px;scroll-margin-top:20px}
.result-top {display:flex;justify-content:space-between;align-items:center;gap:15px;margin-bottom:20px}
.result h2 {font:800 20px Manrope;color:var(--navy);overflow-wrap:anywhere}
.download {background:#edf8f2;color:#168c61;padding:10px 14px;border-radius:8px;text-decoration:none;font-size:11px;font-weight:700}
.report-content {white-space:pre-wrap;line-height:1.85;font-size:13px;color:#4e5b72;overflow-wrap:anywhere}
.notice {border-top:1px solid var(--border);margin-top:20px;padding-top:15px;font-size:10px;color:#929db0}
.library {background:#fff;border:1px solid var(--border);border-radius:15px;overflow:hidden}
.report-row {display:flex;align-items:center;gap:14px;padding:16px 19px;border-bottom:1px solid #f0f2f6}
.report-row:last-child {border:0}
.file-icon {width:37px;height:37px;border-radius:10px;background:#f0efff;color:#756ce7;display:grid;place-items:center}
.report-info {flex:1;min-width:0}
.report-info strong {font-size:12px;display:block;overflow-wrap:anywhere}
.report-info small {font-size:10px;color:#9ba5b5;display:block;margin-top:5px}
.row-download {color:#6470d8;font-size:11px;text-decoration:none;font-weight:700}
.empty {padding:35px;text-align:center;color:#a0a9b9;font-size:12px}
.empty i {font-size:28px;color:#c4c7ef;margin-bottom:12px}
footer {display:flex;justify-content:space-between;gap:10px;color:#a1aabb;font-size:10px;margin-top:30px;padding-bottom:15px}
@media(max-width:900px) {
    .sidebar {width:205px}
    .main {margin-left:205px;width:calc(100% - 205px);padding:25px 3%}
    .hero-art {opacity:.5;width:130px}
}
@media(max-width:650px) {
    .sidebar {position:relative;width:100%;height:auto;padding:15px;display:block}
    .brand {margin-bottom:18px}
    .nav {display:flex;overflow:auto}
    .nav-label,.sidebar-bottom {display:none}
    .nav a {white-space:nowrap;padding:10px;font-size:11px}
    .app {display:block}
    .main {margin:0;width:100%;padding:22px 16px}
    .hero {padding:26px 22px}
    .hero-art {display:none}
    .stats {gap:8px}
    .stat {padding:13px 10px}
    .stat h3 {font-size:19px}
    .stat-top {font-size:10px}
    .stat-icon {width:30px;height:30px}
    .section-head {align-items:start}
    .powered {display:none}
    .panel {padding:17px}
    .form-footer {align-items:start;flex-direction:column}
    .generate {width:100%}
    footer {flex-direction:column}
}
</style>
</head>
<body>
<div class="app">

<aside class="sidebar">
    <div class="brand">
        <div class="brand-icon"><i class="fa-solid fa-atom"></i></div>
        <div><h2>Research<span>AI</span></h2><small>INTELLIGENCE WORKSPACE</small></div>
    </div>
    <div class="nav-label">WORKSPACE</div>
    <nav class="nav">
        <a class="active" href="#"><i class="fa-solid fa-grid-2"></i> Overview</a>
        <a href="#studio"><i class="fa-solid fa-magnifying-glass-chart"></i> Research Studio</a>
        <a href="#library"><i class="fa-regular fa-folder-open"></i> Report Library</a>
    </nav>
    <div class="sidebar-bottom">
        <div class="engine">
            <span class="dot"></span>
            <div><strong>AI Engine Active</strong><small>Gemini integration</small></div>
        </div>
        <div class="profile">
            <div class="avatar">RA</div>
            <div><strong>Research Assistant</strong><small>Student Workspace</small></div>
        </div>
    </div>
</aside>

<main class="main">
    <header class="topbar">
        <div>
            <div class="crumb">Workspace <span>/</span> Overview</div>
            <h1>Research Dashboard</h1>
        </div>
        <div class="top-right"><span class="online">● System Online</span></div>
    </header>

    <section class="hero">
        <div class="hero-content">
            <div class="eyebrow">✦ YOUR AI RESEARCH PARTNER</div>
            <h2>Turn questions into<br><span>meaningful discoveries.</span></h2>
            <p>Explore ideas, generate structured research reports, and organize your knowledge in one intelligent workspace.</p>
            <a class="primary" href="#studio">Start researching <i class="fa-solid fa-arrow-right"></i></a>
        </div>
        <div class="hero-art">
            <div class="art-ring"></div><div class="art-ring two"></div>
            <i class="fa-solid fa-atom atom"></i>
        </div>
    </section>

    <section class="stats">
        <div class="stat">
            <div class="stat-top">Total Reports <span class="stat-icon purple"><i class="fa-regular fa-file-lines"></i></span></div>
            <h3>{{ reports|length }}</h3><small>Saved research reports</small>
        </div>
        <div class="stat">
            <div class="stat-top">AI Engine <span class="stat-icon blue"><i class="fa-solid fa-microchip"></i></span></div>
            <h3>Online</h3><small>Gemini integration configured</small>
        </div>
        <div class="stat">
            <div class="stat-top">Workspace <span class="stat-icon green"><i class="fa-solid fa-layer-group"></i></span></div>
            <h3>Active</h3><small>Research environment</small>
        </div>
    </section>

    <section id="studio">
        <div class="section-head">
            <div><div class="kicker">INTELLIGENT RESEARCH</div><h2>Research Studio</h2><p>Enter a topic and let AI organize your research.</p></div>
            <span class="powered">✦ Powered by Gemini</span>
        </div>

        <div class="panel">
            <div class="panel-title">
                <div class="panel-icon"><i class="fa-solid fa-wand-magic-sparkles"></i></div>
                <div><h3>Start a new research task</h3><p>Describe the subject you want to explore.</p></div>
            </div>
            <label for="topic">RESEARCH TOPIC</label>
            <textarea id="topic" placeholder="Example: The impact of Artificial Intelligence on modern healthcare..."></textarea>
            <div class="form-footer">
                <span class="hint"><i class="fa-solid fa-circle-info"></i> Use a clear and specific research topic.</span>
                <button class="generate" id="generateBtn" onclick="generateResearch()"><i class="fa-solid fa-wand-magic-sparkles"></i> Generate Research</button>
            </div>
            <div id="loading" class="loading" hidden>⏳ Research in progress... AI is preparing your report. Please wait.</div>
            <div id="error" class="error" hidden></div>
        </div>
    </section>

    <section class="result" id="result" hidden>
        <div class="result-top">
            <div><div class="kicker">GENERATED CONTENT</div><h2 id="resultTitle">Research Report</h2></div>
            <a class="download" id="download" href="#"><i class="fa-solid fa-download"></i> Download TXT</a>
        </div>
        <div class="report-content" id="reportContent"></div>
        <div class="notice">ⓘ AI-generated content should be checked against reliable academic sources before formal use.</div>
    </section>

    <section id="library">
        <div class="section-head">
            <div><div class="kicker">YOUR KNOWLEDGE BASE</div><h2>Recent Research Reports</h2><p>Access your previously generated research.</p></div>
        </div>
        <div class="library">
        {% if reports %}
            {% for report in reports %}
            <div class="report-row">
                <div class="file-icon"><i class="fa-regular fa-file-lines"></i></div>
                <div class="report-info"><strong>{{ report.name }}</strong><small>{{ report.date }} · {{ report.size }} KB</small></div>
                <a class="row-download" href="/download/{{ report.name }}"><i class="fa-solid fa-download"></i> Download</a>
            </div>
            {% endfor %}
        {% else %}
            <div class="empty"><i class="fa-regular fa-folder-open"></i><p>Your research library is empty. Generate your first report to see it here.</p></div>
        {% endif %}
        </div>
    </section>

    <footer><span>ResearchAI · Intelligent Research Workspace</span><span>Built with Python, Flask & Gemini AI</span></footer>
</main>
</div>

<script>
async function generateResearch() {
    const topic = document.getElementById("topic").value.trim();
    const button = document.getElementById("generateBtn");
    const loading = document.getElementById("loading");
    const error = document.getElementById("error");
    const result = document.getElementById("result");

    error.hidden = true;
    result.hidden = true;

    if (!topic) {
        error.textContent = "Please enter a research topic first.";
        error.hidden = false;
        return;
    }

    button.disabled = true;
    loading.hidden = false;

    try {
        const response = await fetch("/research", {
            method: "POST",
            headers: {"Content-Type":"application/json"},
            body: JSON.stringify({topic:topic})
        });

        const data = await response.json();
        if (!response.ok) throw new Error(data.error || "Research generation failed.");

        document.getElementById("resultTitle").textContent = data.topic;
        document.getElementById("reportContent").textContent = data.report;
        document.getElementById("download").href = "/download/" + encodeURIComponent(data.filename);

        result.hidden = false;
        result.scrollIntoView({behavior:"smooth"});
    } catch (e) {
        error.textContent = e.message;
        error.hidden = false;
    } finally {
        loading.hidden = true;
        button.disabled = false;
    }
}
</script>
</body>
</html>
"""


def get_reports():
    reports = []
    for filename in sorted(os.listdir(REPORT_DIR), reverse=True):
        if filename.endswith(".txt"):
            path = os.path.join(REPORT_DIR, filename)
            reports.append({
                "name": filename,
                "size": round(os.path.getsize(path) / 1024, 2),
                "date": datetime.fromtimestamp(
                    os.path.getmtime(path)
                ).strftime("%d %b %Y, %I:%M %p")
            })
    return reports


@app.route("/")
def home():
    return render_template_string(HTML, reports=get_reports())


@app.route("/research", methods=["POST"])
def research():
    data = request.get_json(silent=True) or {}
    topic = data.get("topic", "").strip()

    if not topic:
        return jsonify({"error": "Please enter a research topic."}), 400

    try:
        report = conduct_research(topic)

        if not report or report.startswith("Research error:"):
            return jsonify({"error": report or "AI returned an empty report."}), 500

        filename = datetime.now().strftime("research_%Y%m%d_%H%M%S.txt")
        path = os.path.join(REPORT_DIR, filename)

        with open(path, "w", encoding="utf-8") as file:
            file.write(f"Research Topic: {topic}\n\n{report}")

        return jsonify({
            "topic": topic,
            "report": report,
            "filename": filename
        })

    except Exception:
        app.logger.exception("Research generation failed")
        return jsonify({"error": "Unable to generate report. Please try again."}), 500


@app.route("/download/<filename>")
def download(filename):
    if not filename.startswith("research_") or not filename.endswith(".txt"):
        return "Invalid filename", 400

    path = os.path.join(REPORT_DIR, filename)
    if not os.path.isfile(path):
        return "Report not found", 404

    return send_from_directory(REPORT_DIR, filename, as_attachment=True)


if __name__ == "__main__":
   import webbrowser
from threading import Timer

def open_dashboard():
    webbrowser.open("http://127.0.0.1:5000")

if __name__ == "__main__":
    Timer(2, open_dashboard).start()
    app.run(debug=False)