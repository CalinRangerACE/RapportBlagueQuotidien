#!/usr/bin/env python3
"""
Rapport quotidien : la blague du jour en PDF.

La blague est fournie par Claude (ou par vous) en argument ou via l'entrée standard.

Exemples :
    python rapport_blague.py "Pourquoi les plongeurs plongent-ils en arrière ? Parce que sinon ils tombent dans le bateau."
    echo "Ma blague" | python rapport_blague.py
    python rapport_blague.py "Ma blague" --auteur "Claude" --sortie blague.pdf

Dépendance : pip install reportlab
"""

import argparse
import sys
from datetime import date
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Spacer

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
        "août", "septembre", "octobre", "novembre", "décembre"]
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]


def date_fr(d: date) -> str:
    return f"{JOURS[d.weekday()].capitalize()} {d.day} {MOIS[d.month - 1]} {d.year}"


def generer_pdf(blague: str, sortie: str, auteur: str, jour: date) -> None:
    doc = SimpleDocTemplate(
        sortie, pagesize=letter,
        leftMargin=1 * inch, rightMargin=1 * inch,
        topMargin=1 * inch, bottomMargin=1 * inch,
        title=f"Blague du jour – {jour.isoformat()}", author=auteur,
    )

    titre = ParagraphStyle("titre", fontName="Helvetica-Bold", fontSize=24,
                           leading=30, textColor=colors.HexColor("#1F3A5F"))
    sous_titre = ParagraphStyle("sous_titre", fontName="Helvetica", fontSize=12,
                                leading=16, textColor=colors.HexColor("#6B7280"))
    corps = ParagraphStyle("corps", fontName="Helvetica", fontSize=16,
                           leading=24, textColor=colors.HexColor("#111827"))
    pied = ParagraphStyle("pied", fontName="Helvetica-Oblique", fontSize=10,
                          leading=14, textColor=colors.HexColor("#6B7280"))

    texte = escape(blague.strip()).replace("\n", "<br/>")

    elements = [
        Paragraph("Rapport quotidien : la blague du jour", titre),
        Spacer(1, 6),
        Paragraph(date_fr(jour), sous_titre),
        Spacer(1, 14),
        HRFlowable(width="100%", thickness=1, color=colors.HexColor("#D1D5DB")),
        Spacer(1, 28),
        Paragraph(texte, corps),
        Spacer(1, 40),
        HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#E5E7EB")),
        Spacer(1, 8),
        Paragraph(f"Blague fournie par {escape(auteur)}", pied),
    ]
    doc.build(elements)


def main() -> None:
    parser = argparse.ArgumentParser(description="Génère le PDF de la blague du jour.")
    parser.add_argument("blague", nargs="?", help="Texte de la blague (sinon lu sur l'entrée standard)")
    parser.add_argument("--auteur", default="Claude", help="Qui a fourni la blague (défaut : Claude)")
    parser.add_argument("--sortie", help="Chemin du PDF (défaut : blague_du_jour_AAAA-MM-JJ.pdf)")
    args = parser.parse_args()

    blague = args.blague
    if not blague and not sys.stdin.isatty():
        blague = sys.stdin.read()
    if not blague or not blague.strip():
        parser.error("aucune blague fournie (argument ou entrée standard).")

    jour = date.today()
    sortie = args.sortie or f"blague_du_jour_{jour.isoformat()}.pdf"
    generer_pdf(blague, sortie, args.auteur, jour)
    print(f"PDF créé : {sortie}")


if __name__ == "__main__":
    main()
