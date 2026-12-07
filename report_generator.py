from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_risk_report(sme_evidence, risk_register):

    file_name = "CyberShield_Risk_Assessment_Report.pdf"

    doc = SimpleDocTemplate(
        file_name,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "TitleStyle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.darkblue,
        fontSize=22
    )

    story = []

    # Report Title
    story.append(
        Paragraph("CyberShield", title_style)
    )

    story.append(
        Paragraph(
            "SME Cybersecurity Risk Assessment Report",
            styles["Heading2"]
        )
    )

    story.append(Spacer(1, 20))

    # SME Information
    story.append(
        Paragraph("1. Business Information", styles["Heading1"])
    )

    for key, value in sme_evidence.items():

        story.append(
            Paragraph(
                f"<b>{key}:</b> {value}",
                styles["Normal"]
            )
        )

        story.append(Spacer(1, 5))

    story.append(Spacer(1, 15))

    # Risk Assessment
    story.append(
        Paragraph("2. Risk Assessment Results", styles["Heading1"])
    )

    table_data = [
        [
            "Risk ID",
            "Threat",
            "Likelihood",
            "Impact",
            "Score",
            "Risk Level"
        ]
    ]

    for risk in risk_register:

        table_data.append([
            risk["Risk ID"],
            risk["Threat"],
            risk["Likelihood"],
            risk["Impact"],
            f'{risk["Risk Score"]}/25',
            risk["Risk Level"]
        ])

    table = Table(
        table_data,
        repeatRows=1
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 8)
        ])
    )

    story.append(table)

    story.append(Spacer(1, 20))

    # Recommendations
    story.append(
        Paragraph("3. Recommended Security Measures", styles["Heading1"])
    )

    for risk in risk_register:

        story.append(
            Paragraph(
                f'<b>{risk["Threat"]}</b>',
                styles["Heading3"]
            )
        )

        for recommendation in risk["Recommendations"]:

            story.append(
                Paragraph(
                    f"• {recommendation}",
                    styles["Normal"]
                )
            )

            story.append(Spacer(1, 4))

    # Generate PDF
    doc.build(story)

    print(f"\nPDF Report Generated Successfully: {file_name}")

      