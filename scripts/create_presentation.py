from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from html import escape


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "presentation"
OUT_FILE = OUT_DIR / "AI_Research_Assistant_Presentation.pptx"


SLIDES = [
    {
        "title": "AI Research Assistant",
        "subtitle": "An agentic RAG system for analyzing research PDFs",
        "bullets": [
            "Upload research papers",
            "Ask evidence-grounded questions",
            "Run agent workflows: summarize, methods, gaps, review notes",
        ],
        "footer": "Research Assistance Project",
    },
    {
        "title": "Problem Statement",
        "bullets": [
            "Research papers are long, technical, and time-consuming to analyze.",
            "Normal chatbots answer from model memory and may hallucinate.",
            "Researchers need answers grounded in the actual uploaded paper.",
            "They also need structured workflows, not only one-question chat.",
        ],
    },
    {
        "title": "Proposed Solution",
        "bullets": [
            "A local AI research assistant that indexes uploaded PDFs.",
            "Uses Gemini embeddings for semantic retrieval.",
            "Uses Gemini generation for final source-grounded answers.",
            "Adds an agent layer that plans and runs multi-step research tasks.",
        ],
    },
    {
        "title": "Core Features",
        "bullets": [
            "PDF upload and text extraction",
            "Chunking with overlap for better context preservation",
            "Embedding-based retrieval with keyword scoring",
            "Agent modes for summary, methodology, research gaps, and review notes",
            "Visible agent plan and source snippets",
        ],
    },
    {
        "title": "Technology Stack",
        "columns": [
            ("Frontend", ["React", "Vite", "Axios", "Agent mode UI"]),
            ("Backend", ["Node.js", "Express", "Multer", "pdf-parse"]),
            ("AI Layer", ["Gemini API", "Gemini embeddings", "Agentic RAG workflow"]),
        ],
    },
    {
        "title": "High-Level Architecture",
        "diagram": "architecture",
        "bullets": [
            "React frontend talks to Express backend.",
            "Backend extracts PDFs, embeds chunks, retrieves evidence, and calls Gemini.",
            "The agent service coordinates planning, retrieval, and synthesis.",
        ],
    },
    {
        "title": "PDF Indexing Flow",
        "diagram": "indexing",
        "bullets": [
            "PDF is uploaded through the UI.",
            "Backend extracts text and splits it into chunks.",
            "Each chunk is embedded and stored in the vector index.",
        ],
    },
    {
        "title": "Agentic Research Flow",
        "diagram": "agent",
        "bullets": [
            "User selects an agent mode and enters a goal.",
            "Agent creates a mode-specific plan.",
            "Each step retrieves evidence independently.",
            "Gemini synthesizes the final answer with step-based sources.",
        ],
    },
    {
        "title": "What Makes It Agentic?",
        "bullets": [
            "It does not perform only one retrieve-and-answer call.",
            "It creates a multi-step research plan.",
            "It uses retrieval as a tool for each step.",
            "It synthesizes across collected evidence.",
            "It exposes an execution trace through the Agent Plan.",
        ],
    },
    {
        "title": "Agent Modes",
        "columns": [
            ("Answer", ["Direct question answering", "Finds direct and supporting evidence"]),
            ("Summarize", ["Focus", "Methodology", "Findings and conclusion"]),
            ("Methods", ["Design", "Materials", "Measurements and analysis"]),
            ("Gaps", ["Limitations", "Scope boundaries", "Open questions"]),
            ("Review Notes", ["Contribution", "Prior work", "Reusable literature notes"]),
        ],
    },
    {
        "title": "System Design: Backend Services",
        "diagram": "services",
        "bullets": [
            "pdfService extracts text from uploaded PDFs.",
            "embeddingService creates Gemini embeddings.",
            "vectorService chunks, indexes, and searches documents.",
            "agentService manages plans, tool use, and answer synthesis.",
        ],
    },
    {
        "title": "Demo Flow",
        "bullets": [
            "Start backend: cd backend && npm start",
            "Start frontend: cd frontend && npm run dev",
            "Open http://127.0.0.1:5173/",
            "Upload a research PDF",
            "Choose Summarize, Methods, Gaps, or Review Notes",
            "Show the Agent Plan, answer, and source snippets",
        ],
    },
    {
        "title": "Current Status",
        "bullets": [
            "Completed as a functional prototype.",
            "Backend checks pass.",
            "Frontend build passes.",
            "Documentation and system design diagrams are included.",
            "Ready for local demo or academic presentation.",
        ],
    },
    {
        "title": "Limitations",
        "bullets": [
            "Vector index is in memory and resets after backend restart.",
            "No user authentication or session isolation.",
            "No page-level citations yet.",
            "No background indexing job progress.",
            "No production deployment configuration yet.",
        ],
    },
    {
        "title": "Future Scope",
        "bullets": [
            "Add persistent vector database such as ChromaDB.",
            "Add page-aware citations and section detection.",
            "Add multi-document comparison.",
            "Add report export to Markdown or DOCX.",
            "Add dynamic planner and more tools like web search or table extraction.",
        ],
    },
    {
        "title": "Conclusion",
        "bullets": [
            "The system converts research PDFs into searchable evidence.",
            "The agent layer performs planned, multi-step document analysis.",
            "The project demonstrates agentic RAG in a practical research workflow.",
            "It is complete as a working prototype and ready for presentation.",
        ],
    },
]


def tx_body(text, size=2800, bold=False, color="1F2933"):
    b = "1" if bold else "0"
    return (
        f'<a:r><a:rPr lang="en-US" sz="{size}" b="{b}">'
        f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill></a:rPr>'
        f'<a:t>{escape(text)}</a:t></a:r>'
    )


def shape_text(shape_id, x, y, cx, cy, text, size=2800, bold=False, color="1F2933"):
    return f"""
    <p:sp>
      <p:nvSpPr><p:cNvPr id="{shape_id}" name="TextBox {shape_id}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
      <p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/><a:ln><a:noFill/></a:ln></p:spPr>
      <p:txBody><a:bodyPr wrap="square"/><a:lstStyle/><a:p>{tx_body(text, size, bold, color)}</a:p></p:txBody>
    </p:sp>
    """


def bullet_list(start_id, bullets, x=850000, y=1900000, cx=10500000, line_h=620000):
    parts = []
    for i, bullet in enumerate(bullets):
        parts.append(shape_text(start_id + i, x, y + i * line_h, cx, 480000, f"- {bullet}", 2300))
    return "\n".join(parts)


def rect(shape_id, x, y, cx, cy, text, fill="EAF4EF", line="5B9A7C", size=2100):
    return f"""
    <p:sp>
      <p:nvSpPr><p:cNvPr id="{shape_id}" name="Box {shape_id}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
      <p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="roundRect"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="{fill}"/></a:solidFill><a:ln w="18000"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln></p:spPr>
      <p:txBody><a:bodyPr wrap="square" anchor="mid"/><a:lstStyle/><a:p><a:pPr algn="ctr"/>{tx_body(text, size, True)}</a:p></p:txBody>
    </p:sp>
    """


def connector(shape_id, x1, y1, x2, y2):
    x = min(x1, x2)
    y = min(y1, y2)
    cx = abs(x2 - x1) or 1
    cy = abs(y2 - y1) or 1
    return f"""
    <p:cxnSp>
      <p:nvCxnSpPr><p:cNvPr id="{shape_id}" name="Connector {shape_id}"/><p:cNvCxnSpPr/><p:nvPr/></p:nvCxnSpPr>
      <p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="line"><a:avLst/></a:prstGeom><a:ln w="22000"><a:solidFill><a:srgbClr val="62756F"/></a:solidFill><a:tailEnd type="none"/><a:headEnd type="triangle"/></a:ln></p:spPr>
    </p:cxnSp>
    """


def diagram(kind):
    if kind == "architecture":
        boxes = [
            (20, 750000, 1800000, "User"),
            (21, 2650000, 1800000, "React UI"),
            (22, 4700000, 1800000, "Express API"),
            (23, 6800000, 1100000, "PDF Service"),
            (24, 6800000, 1900000, "Agent Service"),
            (25, 6800000, 2700000, "Vector Index"),
            (26, 9000000, 1900000, "Gemini API"),
        ]
        xml = [rect(i, x, y, 1500000, 520000, t) for i, x, y, t in boxes]
        xml += [
            connector(40, 2250000, 2060000, 2650000, 2060000),
            connector(41, 4150000, 2060000, 4700000, 2060000),
            connector(42, 6200000, 2060000, 6800000, 1360000),
            connector(43, 6200000, 2060000, 6800000, 2160000),
            connector(44, 6200000, 2060000, 6800000, 2960000),
            connector(45, 8300000, 2160000, 9000000, 2160000),
        ]
        return "\n".join(xml)
    if kind == "indexing":
        labels = ["Upload PDF", "Extract Text", "Chunk Text", "Embed Chunks", "Store Index"]
        xml = []
        for i, label in enumerate(labels):
            x = 800000 + i * 2050000
            xml.append(rect(30 + i, x, 1900000, 1550000, 560000, label, fill="FFF4E8", line="D16F3C"))
            if i:
                xml.append(connector(50 + i, x - 500000, 2180000, x, 2180000))
        return "\n".join(xml)
    if kind == "agent":
        rows = [
            ("User Goal", "Agent Mode", "Research Plan"),
            ("Step 1 Search", "Step 2 Search", "Step 3 Search"),
            ("Evidence Bundle", "Gemini Synthesis", "Answer + Trace"),
        ]
        xml = []
        sid = 60
        for r, row in enumerate(rows):
            for c, label in enumerate(row):
                xml.append(rect(sid, 950000 + c * 3100000, 1200000 + r * 1050000, 2200000, 520000, label, fill="EEF0FF", line="8B78C4"))
                sid += 1
        xml += [
            connector(80, 3150000, 1460000, 4050000, 1460000),
            connector(81, 6250000, 1460000, 7150000, 1460000),
            connector(82, 8250000, 1720000, 2050000, 2250000),
            connector(83, 8250000, 1720000, 5150000, 2250000),
            connector(84, 8250000, 1720000, 8250000, 2250000),
            connector(85, 5150000, 2770000, 2050000, 3300000),
            connector(86, 5150000, 2770000, 5150000, 3300000),
            connector(87, 5150000, 2770000, 8250000, 3300000),
            connector(88, 4250000, 3560000, 5150000, 3560000),
            connector(89, 7350000, 3560000, 8250000, 3560000),
        ]
        return "\n".join(xml)
    if kind == "services":
        center = rect(90, 5000000, 1850000, 2100000, 620000, "server.js", fill="EAF4EF", line="5B9A7C")
        services = [
            (91, 1000000, 950000, "pdfService"),
            (92, 1000000, 3000000, "embeddingService"),
            (93, 8600000, 950000, "vectorService"),
            (94, 8600000, 3000000, "agentService"),
        ]
        xml = [center] + [rect(i, x, y, 2200000, 560000, t, fill="FFF4E8", line="D16F3C") for i, x, y, t in services]
        xml += [
            connector(95, 3200000, 1230000, 5000000, 2000000),
            connector(96, 3200000, 3280000, 5000000, 2350000),
            connector(97, 7100000, 2000000, 8600000, 1230000),
            connector(98, 7100000, 2350000, 8600000, 3280000),
        ]
        return "\n".join(xml)
    return ""


def columns(start_id, columns_data):
    width = 10400000 // len(columns_data)
    xml = []
    for i, (heading, items) in enumerate(columns_data):
        x = 850000 + i * width
        xml.append(rect(start_id + i, x, 1850000, width - 220000, 520000, heading, fill="EAF4EF", line="5B9A7C"))
        xml.append(bullet_list(start_id + 20 + i * 10, items, x=x + 100000, y=2550000, cx=width - 350000, line_h=430000))
    return "\n".join(xml)


def slide_xml(slide, index):
    title = shape_text(2, 650000, 420000, 11000000, 620000, slide["title"], 3800, True, "21362F")
    subtitle = ""
    if slide.get("subtitle"):
        subtitle = shape_text(3, 650000, 1040000, 11000000, 460000, slide["subtitle"], 2400, False, "5E6C67")
    body = ""
    if "columns" in slide:
        body = columns(10, slide["columns"])
    elif "diagram" in slide:
        body = diagram(slide["diagram"])
        if slide.get("bullets"):
            body += bullet_list(120, slide["bullets"], x=900000, y=4400000, cx=10500000, line_h=430000)
    else:
        y = 1800000 if subtitle else 1550000
        body = bullet_list(10, slide.get("bullets", []), y=y, line_h=620000)
    footer = ""
    if slide.get("footer"):
        footer = shape_text(150, 650000, 6350000, 11000000, 300000, slide["footer"], 1500, False, "6B7280")
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
       xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
       xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld>
    <p:bg><p:bgPr><a:solidFill><a:srgbClr val="F7F5EF"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
      {title}
      {subtitle}
      {body}
      {footer}
    </p:spTree>
  </p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sld>"""


def content_types():
    slide_overrides = "\n".join(
        f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
        for i in range(1, len(SLIDES) + 1)
    )
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>
  <Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>
  <Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>
  <Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>
  <Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
  <Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
  {slide_overrides}
</Types>"""


def presentation_xml():
    sld_ids = "\n".join(
        f'<p:sldId id="{255 + i}" r:id="rId{i}"/>' for i in range(1, len(SLIDES) + 1)
    )
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
                xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
                xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId{len(SLIDES) + 1}"/></p:sldMasterIdLst>
  <p:sldIdLst>{sld_ids}</p:sldIdLst>
  <p:sldSz cx="12192000" cy="6858000" type="wide"/>
  <p:notesSz cx="6858000" cy="9144000"/>
</p:presentation>"""


def presentation_rels():
    rels = "\n".join(
        f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>'
        for i in range(1, len(SLIDES) + 1)
    )
    rels += f'\n<Relationship Id="rId{len(SLIDES) + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>'
    rels += f'\n<Relationship Id="rId{len(SLIDES) + 2}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>'
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
{rels}
</Relationships>"""


ROOT_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>"""


SLIDE_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
</Relationships>"""


LAYOUT_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>
</Relationships>"""


MASTER_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>
</Relationships>"""


SLIDE_LAYOUT = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
             xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
             xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank">
  <p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sldLayout>"""


SLIDE_MASTER = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
             xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
             xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>
  <p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>
  <p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>
  <p:txStyles><p:titleStyle/><p:bodyStyle/><p:otherStyle/></p:txStyles>
</p:sldMaster>"""


THEME = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Research Theme">
  <a:themeElements>
    <a:clrScheme name="Research"><a:dk1><a:srgbClr val="21362F"/></a:dk1><a:lt1><a:srgbClr val="F7F5EF"/></a:lt1><a:dk2><a:srgbClr val="1F2933"/></a:dk2><a:lt2><a:srgbClr val="FFFFFF"/></a:lt2><a:accent1><a:srgbClr val="5B9A7C"/></a:accent1><a:accent2><a:srgbClr val="D16F3C"/></a:accent2><a:accent3><a:srgbClr val="8B78C4"/></a:accent3><a:accent4><a:srgbClr val="D0B45B"/></a:accent4><a:accent5><a:srgbClr val="62756F"/></a:accent5><a:accent6><a:srgbClr val="FFF4E8"/></a:accent6><a:hlink><a:srgbClr val="27624E"/></a:hlink><a:folHlink><a:srgbClr val="5B4A8F"/></a:folHlink></a:clrScheme>
    <a:fontScheme name="Office"><a:majorFont><a:latin typeface="Aptos Display"/></a:majorFont><a:minorFont><a:latin typeface="Aptos"/></a:minorFont></a:fontScheme>
    <a:fmtScheme name="Office"><a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst><a:lnStyleLst><a:ln w="6350"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst><a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst><a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst></a:fmtScheme>
  </a:themeElements>
</a:theme>"""


CORE = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
                   xmlns:dc="http://purl.org/dc/elements/1.1/"
                   xmlns:dcterms="http://purl.org/dc/terms/"
                   xmlns:dcmitype="http://purl.org/dc/dcmitype/"
                   xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>AI Research Assistant Presentation</dc:title>
  <dc:creator>Codex</dc:creator>
</cp:coreProperties>"""


APP = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"
            xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">
  <Application>Microsoft PowerPoint</Application>
</Properties>"""


def create():
    OUT_DIR.mkdir(exist_ok=True)
    with ZipFile(OUT_FILE, "w", ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types())
        z.writestr("_rels/.rels", ROOT_RELS)
        z.writestr("docProps/core.xml", CORE)
        z.writestr("docProps/app.xml", APP)
        z.writestr("ppt/presentation.xml", presentation_xml())
        z.writestr("ppt/_rels/presentation.xml.rels", presentation_rels())
        z.writestr("ppt/slideMasters/slideMaster1.xml", SLIDE_MASTER)
        z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", MASTER_RELS)
        z.writestr("ppt/slideLayouts/slideLayout1.xml", SLIDE_LAYOUT)
        z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", LAYOUT_RELS)
        z.writestr("ppt/theme/theme1.xml", THEME)
        for i, slide in enumerate(SLIDES, start=1):
            z.writestr(f"ppt/slides/slide{i}.xml", slide_xml(slide, i))
            z.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", SLIDE_RELS)
    print(OUT_FILE)


if __name__ == "__main__":
    create()
