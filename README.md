# 🎙️ Teleprompter Pro (Prompting)

> **Application web autonome de prompteur vidéo de studio broadcast**, conçue pour un défilement ultra-fluide à 60 FPS, avec prise en charge du mode miroir pour verre semi-réfléchissant (*beamsplitter*) et interface furtive sans distraction.

---

## 🎯 Fonctionnalités Clés

- ⚡ **Moteur de Défilement Sous-Pixel 60 FPS** :
  - Animation interpolée par `requestAnimationFrame` garantissant un défilement continu sans micro-saccades.
  - Vitesse réglable en direct (mots par minute ou pixels par seconde).
- 🪞 **Mode Miroir Optique (Hardware Ready)** :
  - Inversion horizontale (`transform: scaleX(-1)`) et verticale pour l'utilisation sur verre de téléprompteur professionnel ou montages sur caméra reflex / iPad.
- 👁️ **Ligne de Regard Optimale (Eyeline Guide)** :
  - Repère visuel horizontal fixé à la hauteur naturelle du regard (~20vh du haut) pour maintenir le contact visuel avec l'objectif de la caméra.
  - Masque de dégradé supérieur et inférieur (`mask-image: linear-gradient`) évitant de lire trop tôt ou trop tard.
- 🥷 **Interface Furtive ("Vanishing Interface")** :
  - Dès que la lecture démarre, le curseur de la souris, les réglages et les barres d'outils s'estompent à 100% pour éliminer toute distraction visuelle.
- ⏱️ **Métriques d'Élocution en Direct** :
  - Calculateur dynamique du temps de parole estimé et décompte des mots.

---

## 🏗️ Structure du Dossier

```
Prompting/
├── teleprompter.html          # Application complète tout-en-un (HTML5 / CSS / Vanilla JS)
└── README.md                  # Documentation technique
```

---

## ⌨️ Raccourcis Clavier en Direct

| Raccourci | Action |
|---|---|
| `Espace` | Démarrer / Mettre en pause le défilement |
| `Flèche Haut` / `Flèche Bas` | Augmenter / Diminuer la vitesse de défilement |
| `R` | Réinitialiser et revenir au tout début du texte |
| `M` | Activer / Désactiver le mode miroir (pour prompteur physique) |
| `F` | Basculer en mode Plein Écran |
| `Échap` | Quitter le plein écran ou afficher les réglages |

---

## 🚀 Utilisation

1. Ouvrir directement `teleprompter.html` dans votre navigateur web (Google Chrome, Safari, Edge, Firefox).
2. Coller ou saisir votre texte dans la zone d'édition.
3. Ajuster la taille de la police et la vitesse souhaitée.
4. Appuyer sur `F` pour passer en plein écran puis sur `Espace` pour démarrer le prompteur.

---

## 🔍 Validation & Tests Effectués

| Test | Résultat | Notes |
|---|---|---|
| Rendu 60 FPS | ✅ Validé | Boucle `requestAnimationFrame` fluide sans fuite mémoire |
| Mode Miroir | ✅ Validé | Transformations CSS `scaleX(-1)` fonctionnelles sans décalage |
| Raccourcis Clavier | ✅ Validé | Écouteurs `keydown` globaux réactifs |

---

## 🤖 Guide de Reprise pour une IA

Si vous devez faire évoluer ce prompteur :
1. **Défilement Vocal Automatique (Voice-Activated Auto-Scroll)** :
   - Brancher l'API `webkitSpeechRecognition` pour suivre la voix de l'orateur et faire avancer le texte mot par mot selon son débit réel, avec mise en pause automatique s'il s'arrête ou improvise.
2. **Support des Télécommandes & Pédales Bluetooth** :
   - Ajouter la compatibilité avec les touches de télécommandes de présentation (Page Up, Page Down, B, W) et pédales USB/Bluetooth.
3. **Télécommande Smartphone via WebSockets / WebRTC** :
   - Créer un QR code permettant de contrôler la vitesse et la pause depuis un smartphone via un canal de données local peer-to-peer.
