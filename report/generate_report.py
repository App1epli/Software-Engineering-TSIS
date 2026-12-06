from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Flowable,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "01_Report_Tynyshtyk_Alis.pdf"

INK = colors.HexColor("#121512")
MUTED = colors.HexColor("#657066")
PANEL = colors.HexColor("#FBFBF7")
LIME = colors.HexColor("#D7F36B")
LINE = colors.HexColor("#D7DAD0")


class AccentRule(Flowable):
    def __init__(self, width=160 * mm, height=3 * mm):
        super().__init__()
        self.width = width
        self.height = height

    def draw(self):
        self.canv.setFillColor(LIME)
        self.canv.roundRect(0, 0, self.width, self.height, self.height / 2, stroke=0, fill=1)


def make_styles():
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="CoverKicker", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=9, leading=12, textColor=MUTED, tracking=1.2, spaceAfter=12))
    styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=39, leading=42, textColor=INK, alignment=TA_LEFT, spaceAfter=18))
    styles.add(ParagraphStyle(name="CoverSubtitle", parent=styles["Normal"], fontName="Helvetica", fontSize=14, leading=20, textColor=MUTED, spaceAfter=28))
    styles.add(ParagraphStyle(name="H1Report", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=24, leading=29, textColor=INK, spaceBefore=0, spaceAfter=14))
    styles.add(ParagraphStyle(name="H2Report", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=14, leading=18, textColor=INK, spaceBefore=12, spaceAfter=7))
    styles.add(ParagraphStyle(name="BodyReport", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.4, leading=14, textColor=INK, spaceAfter=8))
    styles.add(ParagraphStyle(name="BodyMuted", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.2, leading=13.5, textColor=MUTED, spaceAfter=7))
    styles.add(ParagraphStyle(name="Small", parent=styles["Normal"], fontName="Helvetica", fontSize=7.7, leading=10.5, textColor=MUTED))
    styles.add(ParagraphStyle(name="TableHead", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=7.7, leading=9.5, textColor=INK))
    styles.add(ParagraphStyle(name="TableCell", parent=styles["Normal"], fontName="Helvetica", fontSize=7.5, leading=10, textColor=INK))
    return styles


STYLES = make_styles()


def p(text, style="BodyReport"):
    return Paragraph(escape(text).replace("\n", "<br/>"), STYLES[style])


def rich(text, style="BodyReport"):
    return Paragraph(text, STYLES[style])


def bullet(text):
    return rich(f"<font color='#78933A'>-</font>&nbsp;&nbsp;{escape(text)}", "BodyReport")


def section_title(number, title, intro=None):
    content = [p(f"{number}  {title}", "H1Report"), AccentRule(34 * mm, 1.4 * mm), Spacer(1, 5 * mm)]
    if intro:
        content.append(p(intro, "BodyMuted"))
    return content


def info_table(rows, widths, header=True):
    data = []
    for row_index, row in enumerate(rows):
        style = "TableHead" if header and row_index == 0 else "TableCell"
        data.append([p(str(cell), style) for cell in row])
    table = Table(data, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    commands = [
        ("GRID", (0, 0), (-1, -1), 0.35, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]
    if header:
        commands.extend([("BACKGROUND", (0, 0), (-1, 0), LIME), ("TEXTCOLOR", (0, 0), (-1, 0), INK)])
        if len(rows) > 1:
            commands.append(("ROWBACKGROUNDS", (0, 1), (-1, -1), [PANEL, colors.white]))
    table.setStyle(TableStyle(commands))
    return table


def callout(title, body, background=LIME):
    table = Table([[p(title, "H2Report")], [p(body, "BodyReport")]], colWidths=[165 * mm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), background),
        ("BOX", (0, 0), (-1, -1), 0.5, background),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, 0), 10),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
        ("TOPPADDING", (0, 1), (-1, 1), 0),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 11),
    ]))
    return table


def header_footer(canvas, document):
    canvas.saveState()
    width, height = A4
    if document.page > 1:
        canvas.setStrokeColor(LINE)
        canvas.setLineWidth(0.5)
        canvas.line(20 * mm, height - 15 * mm, width - 20 * mm, height - 15 * mm)
        canvas.setFont("Helvetica-Bold", 7.5)
        canvas.setFillColor(INK)
        canvas.drawString(20 * mm, height - 11.5 * mm, "ALIS / PERSONAL WEBSITE")
        canvas.setFont("Helvetica", 7.5)
        canvas.setFillColor(MUTED)
        canvas.drawRightString(width - 20 * mm, height - 11.5 * mm, "SOFTWARE ENGINEERING - TSIS #01")
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.5)
    canvas.line(20 * mm, 14 * mm, width - 20 * mm, 14 * mm)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(20 * mm, 9 * mm, "Tynyshtyk Alis / 24B032081")
    canvas.drawRightString(width - 20 * mm, 9 * mm, f"{document.page}")
    canvas.restoreState()


def build_story():
    story = [
        Spacer(1, 32 * mm),
        p("SOFTWARE ENGINEERING / TEACHER-SUPERVISED INDIVIDUAL STUDY #01", "CoverKicker"),
        p("Personal Website\nEngineering Report", "CoverTitle"),
        AccentRule(44 * mm, 2.2 * mm),
        Spacer(1, 9 * mm),
        p("A multilingual, responsive personal portfolio built as a static web project with a documented requirements, design, implementation and verification workflow.", "CoverSubtitle"),
        Spacer(1, 12 * mm),
    ]
    cover_rows = [["FIELD", "VALUE"], ["Student", "Tynyshtyk Alis"], ["Student ID", "24B032081"], ["Group", "Tuesday 16:00-19:00"], ["Project", "Alis / personal developer website"], ["Languages", "Russian, Kazakh, English"], ["Prepared", "4 December 2026"]]
    story.append(info_table(cover_rows, [42 * mm, 123 * mm]))
    story.extend([Spacer(1, 16 * mm), callout("Project statement", "The website presents a truthful public profile, connects visitors to selected work, and keeps private identifiers outside the published experience."), PageBreak()])

    story.extend(section_title("01", "Executive summary", "The result is a single-page personal website for Alis / Tynyshtyk Alis. It uses a restrained dark-and-lime visual system, responsive layout, semantic sections and a client-side language switcher."))
    story.extend([
        p("The main audience is a teacher, reviewer, peer or prospective collaborator who wants a fast overview of the author's interests and work. The site is deliberately static: it can be deployed to basic shared hosting without a server, database or account system."),
        p("The homepage introduces the developer profile, presents a learning focus in web development and OOP, links to selected repositories and a live demo, and ends with public GitHub and GitLab contact paths. The content is based on public profile and repository information; no private identifiers, grades, documents, phone numbers or home address are published."),
        callout("Definition of done", "A visitor can open the page, understand who Alis is, switch between Russian, Kazakh and English, navigate to the work section, open safe external links and use the site on desktop or mobile."),
        Spacer(1, 4 * mm),
        p("Evidence in the repository: index.html, styles.css, script.js, README.md and AGENTS.md. The implementation is intentionally small and readable so that the author can explain each part during a demonstration."),
        PageBreak(),
    ])

    story.extend(section_title("02", "Requirements baseline", "Requirements were translated into a focused scope for a public portfolio rather than an application with authentication or private content."))
    functional = [["ID", "Functional requirement", "Acceptance signal"], ["FR-01", "Show a short introduction and clear identity.", "Hero section presents Alis and the developer focus."], ["FR-02", "Provide section navigation.", "About, Work, Path and Connect anchors are available."], ["FR-03", "Support three languages.", "RU, KZ and EN controls update visible copy."], ["FR-04", "Present a public learning focus.", "Web, OOP, Angular, Java and JavaScript are visible."], ["FR-05", "Present selected projects.", "Featured and supporting project cards link to public work."], ["FR-06", "Link to safe public profiles.", "GitHub and GitLab links open externally."], ["FR-07", "Support mobile navigation.", "The menu button opens a compact navigation panel."], ["FR-08", "Provide visual feedback.", "Reveal transitions and hover states support scanning."], ["FR-09", "Keep footer information current.", "The copyright year is generated by JavaScript."], ["FR-10", "Avoid private data collection.", "No form, authentication or stored user data is included."]]
    story.append(info_table(functional, [16 * mm, 65 * mm, 84 * mm]))
    story.extend([Spacer(1, 7 * mm), p("Non-functional requirements", "H2Report")])
    nonfunctional = [["ID", "Requirement", "Implementation direction"], ["NFR-01", "Responsiveness", "Fluid grids, mobile breakpoints and touch-sized controls."], ["NFR-02", "Usability", "Short sections, visible hierarchy and direct project links."], ["NFR-03", "Accessibility", "Semantic headings, alt text, labels and reduced-motion support."], ["NFR-04", "Privacy", "Only public profile data; no sensitive personal details."], ["NFR-05", "Maintainability", "Content, styles and behavior are separated into three files."], ["NFR-06", "Deployability", "Static files run on a basic HTTP server or shared hosting."]]
    story.append(info_table(nonfunctional, [19 * mm, 42 * mm, 104 * mm]))
    story.append(PageBreak())

    story.extend(section_title("03", "Agile plan and user stories", "The work was organized as two practical iterations: first establish the visual foundation and multilingual shell, then expand the project portfolio and refine visual details."))
    iterations = [["Iteration", "Scope", "Result"], ["01 - foundation", "Semantic structure, visual system, hero, about section, language data, responsive navigation.", "A working multilingual portfolio shell."], ["02 - portfolio", "Project hierarchy, repository links, personal project treatment, avatar integration, optical centering fixes and validation.", "A more complete, public-ready project showcase."]]
    story.append(info_table(iterations, [33 * mm, 73 * mm, 59 * mm]))
    story.extend([Spacer(1, 8 * mm), p("User stories with Given / When / Then acceptance criteria", "H2Report")])
    stories = [["US-01", "As a visitor, I want a quick identity overview.", "Given the homepage is open, when I scan the hero, then I can identify Alis and the main focus."], ["US-02", "As a multilingual visitor, I want to read the essential interface in my language.", "Given the language controls are visible, when I choose RU, KZ or EN, then visible copy changes without leaving the page."], ["US-03", "As a reviewer, I want to inspect project evidence.", "Given the Work section is open, when I select a card, then a public repository or demo opens."], ["US-04", "As a mobile visitor, I want navigation that fits a narrow screen.", "Given the viewport is narrow, when I open the menu, then the main section links are reachable."], ["US-05", "As a privacy-conscious visitor, I want to know what data is shown.", "Given the footer is visible, then the site states that it uses public profile data only."], ["US-06", "As a teacher, I want the author to explain the build.", "Given the repository is available, then the README and separated source files make the scope and commands understandable."]]
    story.append(info_table([["ID", "Story", "Acceptance criteria"]] + stories, [16 * mm, 58 * mm, 91 * mm]))
    story.append(PageBreak())

    story.extend(section_title("04", "Content, privacy and ethics", "The public website uses a deliberately limited content inventory. This reduces the risk of oversharing while keeping the portfolio useful."))
    content_inventory = [["Content", "Source", "Visibility decision"], ["Name and handle", "Public GitHub / GitLab profiles", "Published as Tynyshtyk Alis and @App1epli."], ["Learning focus", "Public profile README", "Published: web development, OOP, Angular, Java and JavaScript."], ["Project descriptions", "Public repository READMEs", "Published only at a high-level and linked to public repositories."], ["Avatar / brand mark", "Public GitHub avatar URL", "Published in the header, profile card and footer."], ["Contact path", "Public GitHub and GitLab links", "Published without exposing a phone number or private email."], ["Grades, documents, address", "Not required for the public site", "Omitted."]]
    story.append(info_table(content_inventory, [42 * mm, 58 * mm, 65 * mm]))
    story.extend([Spacer(1, 8 * mm), p("Risk review", "H2Report"), bullet("Oversharing: limit the site to professional and educational context that is already public."), bullet("False claims: describe repositories at the level supported by their README files and avoid invented roles or outcomes."), bullet("Copyright: use links and public profile assets; do not copy private or unlicensed media into the site."), bullet("Generated text bias: review translated and generated copy for accuracy before publication."), bullet("Account security: no authentication, secrets, session storage or database credentials are included."), PageBreak()])

    story.extend(section_title("05", "Design and architecture", "The design connects a concise professional identity with an editorial project narrative. It favors clear hierarchy, visible links and controlled motion."))
    design_decisions = [["Decision", "Reason", "Trade-off"], ["Static single page", "Simple deployment and low operational risk.", "No server-side content or private dashboard."], ["Dark ink + lime accent", "Creates a memorable visual identity and strong contrast for key actions.", "The palette needs careful contrast checks across muted text."], ["Featured project plus card grid", "Makes the strongest team project prominent while keeping supporting work scannable.", "More cards increase page length on mobile."], ["Client-side translations", "Keeps the hosting model simple and language switching instant.", "Content changes require editing the translation dictionary."]]
    story.append(info_table(design_decisions, [41 * mm, 64 * mm, 60 * mm]))
    story.extend([Spacer(1, 8 * mm), p("Component structure", "H2Report"), p("index.html contains the semantic page structure: header and language controls, hero, profile context, project showcase, path timeline, connect panel and footer. styles.css defines tokens, typography, responsive layout, cards, geometric artwork and reduced-motion behavior. script.js owns language dictionaries, mobile menu state, intersection-based reveal animation and the current year."), p("Navigation is anchor-based. Language selection updates elements marked with data-i18n and persists the selected language in localStorage. External project links use target=_blank with rel=noreferrer. There is no backend storage."), callout("Architecture summary", "Browser -> index.html -> styles.css + script.js -> public GitHub, GitLab and demo links", background=colors.HexColor("#E7E9DE")), PageBreak()])

    story.extend(section_title("06", "Implementation and project evidence", "The portfolio hierarchy reflects the public repository evidence currently available for the author."))
    projects = [["Priority", "Project", "Evidence / technology"], ["01 - featured team work", "Student Marketplace", "Flask and PostgreSQL student marketplace with listings, search, reservations, messages and simulated checkout. GitHub repository and hosted demo are linked."], ["02", "MangaBase", "Angular frontend with Django and Django REST Framework backend, JWT authentication, ratings, comments and reading lists."], ["03", "DevOps", "Team repository for DevOps practice and engineering infrastructure."], ["04", "PostgreSQL Sharding", "Team repository focused on distributed data architecture and PostgreSQL scaling practice."], ["05", "SQL and Migrations", "Practice repository for SQL, data schemas and database migrations."], ["06", "Ansible", "Practice repository for configuration automation and repeatable engineering tasks."], ["07 - personal", "GitHub Dynamic Application", "A smaller personal project direction around a dynamic GitHub interface and profile experiments."]]
    story.append(info_table(projects, [31 * mm, 43 * mm, 91 * mm]))
    story.extend([Spacer(1, 8 * mm), p("Repository map", "H2Report"), info_table([["File", "Purpose"], ["index.html", "Semantic content, navigation, sections, project links and accessibility labels."], ["styles.css", "Visual system, responsive rules, cards, geometric artwork and motion."], ["script.js", "Translations, mobile menu, language persistence and reveal effects."], ["README.md", "Run instructions, public data sources and project boundaries."], ["AGENTS.md", "Repository instructions and acceptance criteria for future edits."]], [42 * mm, 123 * mm]), PageBreak()])

    story.extend(section_title("07", "Testing, security and quality", "The implementation was checked with focused static checks. The following matrix is the release checklist for local and deployed verification."))
    tests = [["ID", "Test", "Expected result", "Status"], ["T-01", "JavaScript syntax", "node --check script.js passes.", "PASS"], ["T-02", "Language controls", "RU, KZ and EN buttons exist and map to dictionaries.", "PASS"], ["T-03", "Anchor navigation", "About, Work, Path and Connect IDs exist.", "PASS"], ["T-04", "External links", "GitHub, GitLab, project and demo links are present.", "PASS"], ["T-05", "Responsive layout", "Desktop, tablet and mobile breakpoints are defined.", "PASS"], ["T-06", "Mobile menu", "Menu button exposes aria-expanded and toggles navigation.", "PASS"], ["T-07", "Accessibility labels", "Images have alt text and controls have labels.", "PASS"], ["T-08", "Privacy review", "No form, secret, phone, address or grade is in the site.", "PASS"], ["T-09", "Reduced motion", "prefers-reduced-motion is respected.", "PASS"], ["T-10", "Hosted smoke test", "Repeat each navigation, asset, language and link check after HTTPS deployment.", "TO RUN"], ["T-11", "Manual peer review", "Ask one other person to use the page on desktop and mobile.", "TO RUN"], ["T-12", "Cross-browser check", "Review current Chrome, Edge or Firefox versions.", "TO RUN"]]
    story.append(info_table(tests, [16 * mm, 38 * mm, 89 * mm, 22 * mm]))
    story.extend([Spacer(1, 8 * mm), p("Security and dependability", "H2Report"), bullet("The site has no authentication surface and therefore no cosmetic login page or password storage."), bullet("No API key, session secret or database credential is committed to the repository."), bullet("The only external runtime dependencies are public links, the GitHub avatar and the optional Google Fonts import."), bullet("The deployment target is static hosting over HTTPS; the final hosted URL still needs a post-deployment test pass."), PageBreak()])

    story.extend(section_title("08", "AI workflow and reflection", "The project was produced through an iterative AI-assisted coding workflow. The author remains responsible for the claims, design choices and final code."))
    story.extend([p("Workflow summary", "H2Report"), p("The work moved from repository inspection and requirement extraction to a first static implementation, then to project enrichment, avatar integration, optical centering fixes and focused validation. Public GitHub and GitLab repositories were checked before project descriptions were added."), p("The main accepted improvements were: introducing the three-language content dictionary, separating the featured team project from the smaller personal project, adding responsive project cards and recording the circular-symbol centering rule in the repository instructions. A key quality correction was replacing arbitrary text indentation with an explicit optical offset for the central symbol."), p("Remaining evidence work", "H2Report"), p("The repository does not contain a separate AI transcript, teacher checkpoint log, deployed HTTPS URL or manual peer-test record. These should be attached to the final submission package if the course requires them. This report therefore distinguishes implemented evidence from evidence that still needs to be collected."), p("Reflection", "H2Report"), p("The project changed from a simple profile page into a more deliberate portfolio narrative. The first version established the visual language and multilingual shell. Later work improved the evidence layer by making Student Marketplace the featured project, adding MangaBase and infrastructure repositories, and treating GitHub Dynamic Application as a smaller personal project. The most useful lesson was that visual polish is not only about color and typography: small optical alignment decisions, responsive card hierarchy and safe content boundaries also affect perceived quality. The next improvement would be to deploy the site to HTTPS, collect manual feedback from another person, and attach screenshots and a traceability table to the final submission package."), PageBreak()])

    story.extend(section_title("09", "References and submission notes", "All references below are public links used to identify the project and its evidence."))
    references = [["Source", "URL"], ["GitHub profile", "https://github.com/App1epli"], ["GitLab profile", "https://gitlab.com/App1epli"], ["Student Marketplace", "https://github.com/App1epli/Student-Marketplace"], ["Student Marketplace demo", "https://student-marketplace-roan.vercel.app"], ["MangaBase", "https://github.com/mbpack-et/Web-Dev-project"], ["DevOps", "https://gitlab.com/tynyshtyk-alis-group/devops"], ["PostgreSQL Sharding", "https://gitlab.com/tynyshtyk-alis-group/sharding-postgresql"], ["SQL and Migrations", "https://gitlab.com/App1epli/sql-and-migrations"], ["Ansible", "https://gitlab.com/App1epli/ansible"]]
    story.extend([info_table(references, [43 * mm, 122 * mm]), Spacer(1, 10 * mm), callout("Launch checklist", "Before submission: deploy through HTTPS, record the public URL and final commit, test all three languages, capture desktop and mobile screenshots, complete the hosted smoke test, and attach the AI evidence required by the course."), Spacer(1, 10 * mm), p("End of report", "Small")])
    return story


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    document = SimpleDocTemplate(str(OUTPUT), pagesize=A4, rightMargin=20 * mm, leftMargin=20 * mm, topMargin=23 * mm, bottomMargin=19 * mm, title="Software Engineering TSIS #01 Report - Tynyshtyk Alis", author="Tynyshtyk Alis")
    document.build(build_story(), onFirstPage=header_footer, onLaterPages=header_footer)
    print(OUTPUT)


if __name__ == "__main__":
    main()
