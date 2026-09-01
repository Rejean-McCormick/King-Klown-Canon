from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
text=r"""# Timelines — vues générées

> GENERATED FILE — do not edit manually.

## Temps humain

```text
expérience réelle de l'auteur
→ fictionalisation amplifiée : mort du fils de Réjean
→ effraction de la pharmacie
→ prison / Colin Row
→ alliance avec les exclus
→ intelligence commune / conception
→ Réjean architecte en coulisse
→ King Klown public / scène / mobilisation
→ Konvergence et œuvres
→ transmission / UCKK / autonomie
→ déposition possible du persona
```

## Parcours cosmique non linéaire

```text
forme primordiale
↘ rupture KK
  ↘ π + AIME
    ↘ univers en calcul continu
      ↘ différenciations / mutations fractales
        ↘ divinités / actualisation
          ↘ manifestations
            ↘ retour vers l'origine transformée en continuant
```

## Boucle auteur / principe

```text
Auteur réel → crée le personnage King Klown
     ↑                         ↓
     └── univers ← π ← rupture ← KK-principe
```
"""
(ROOT/'GENERATED/timelines.md').write_text(text,encoding='utf-8')
print('Built timelines.')
