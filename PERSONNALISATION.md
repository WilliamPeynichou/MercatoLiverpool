# 🎨 Personnalisation du Bot de Veille

## ✨ Modifications appliquées (04/02/2026)

### 🤖 Collecteur IA - Focus Développeurs

**Changement majeur :** Le collecteur IA se concentre maintenant **uniquement sur les outils et modèles pour développeurs**.

#### Ce qui est collecté :
✅ **Nouveaux modèles de code** (Codex, GPT pour le code, Claude pour le dev)
✅ **Outils d'IA pour développeurs** (Copilot, Cursor, IDE avec IA)
✅ **APIs et SDKs** pour intégrer l'IA dans les apps
✅ **Annonces de produits** liés au développement
✅ **Mises à jour** des modèles existants

#### Ce qui est filtré :
❌ Articles généraux sur l'IA sans lien avec le dev
❌ Recherche académique pure
❌ IA pour d'autres domaines (santé, finance, etc.)

#### Exemples d'articles pertinents :
- "OpenAI lance Codex 2.0 avec support Python amélioré"
- "GitHub Copilot ajoute le support TypeScript"
- "Cursor IDE intègre GPT-4 Turbo"
- "Claude 3 : nouvelles capacités de génération de code"

### 📋 Format simplifié - Plus clair et digeste

#### En-tête allégé
```
📰 Veille Tech Hebdomadaire
📅 Semaine du DD/MM/YYYY
Voici les nouveautés de la semaine ! 🚀
```

#### Par catégorie - Format uniforme
```
🤖 IA pour Développeurs
🔍 Cette semaine : X actualités sur les nouveaux modèles et outils IA pour le code.

🚀 Nouveautés de la semaine :

1. [Titre de l'article]
   💡 [Résumé court 120 caractères max]
   🔗 [Lien]
   📅 [Date] • [Source]
```

#### Pied de page minimaliste
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Rapport généré le DD/MM/YYYY à HH:MM
💡 Tapez !aide pour voir toutes les commandes
```

### 🎯 Catégories renommées (plus claires)

| Avant | Après |
|-------|-------|
| Intelligence Artificielle | **IA pour Développeurs** |
| Frameworks & Développement Web | **Frameworks & Outils Web** |
| Sécurité Web | **Sécurité & Vulnérabilités** |
| Marché de l'Emploi Web en France | **Marché de l'Emploi Web** |

### 📝 Messages plus concis

#### Synthèse par catégorie
- **IA** : "X actualités sur les nouveaux modèles et outils"
- **Frameworks** : "X mises à jour et articles sur les frameworks"
- **Sécurité** : "X alertes et mises à jour de sécurité"
- **Emploi** : "X articles sur le marché de l'emploi tech"

#### Émojis adaptés
- IA : 🚀 Nouveautés
- Frameworks : 📦 Nouveautés
- Sécurité : 🛡️ Points d'attention
- Emploi : 📈 Tendances

### 🌍 Sources adaptées

#### IA pour Développeurs
- OpenAI (officiel)
- Anthropic (officiel)
- Google AI (officiel)
- Hugging Face
- GitHub Blog
- The Verge AI

#### Frameworks & Outils Web
- React, Next.js, Vue.js, Svelte (officiels)
- Node.js, Deno (officiels)
- Dev.to, MDN (ressources)

#### Sécurité & Vulnérabilités
- **CERT-FR** (prioritaire - français)
- The Hacker News
- Krebs on Security
- Bleeping Computer
- OWASP, PortSwigger

#### Emploi Web
- Welcome to the Jungle (français)
- LesJeudis Tech (français)
- BlogDuModérateur (français)
- FrenchWeb (français)

## 🔍 Système de filtrage intelligent

### Mots-clés pour l'IA (exemples)
```python
- Modèles : "codex", "gpt", "claude", "gemini", "llama"
- Outils : "copilot", "cursor", "codeium", "ide"
- Dev : "code", "coding", "programming", "developer"
- APIs : "api", "sdk", "library", "framework"
- Annonces : "launch", "release", "announcing", "new model"
```

### Comment ça fonctionne
1. Tous les articles sont collectés depuis les flux RSS
2. Pour l'IA, un **filtre intelligent** vérifie si l'article contient des mots-clés dev
3. Seuls les articles pertinents pour les développeurs sont conservés
4. Les 5 meilleurs articles sont affichés par catégorie

## 📊 Statistiques

- **Top 5 articles** par catégorie (au lieu de tous)
- **Résumés limités** à 120 caractères (lecture rapide)
- **Format uniforme** pour toutes les catégories
- **Moins de texte**, plus d'efficacité

## 💡 Avantages de la personnalisation

### Pour les utilisateurs
✅ **Lecture rapide** : ~3-5 minutes par rapport
✅ **Contenu ciblé** : Uniquement ce qui concerne les devs
✅ **100% français** : Messages et synthèses en français
✅ **Plus clair** : Format simplifié et uniforme

### Pour la pertinence
✅ **IA filtrée** : Seulement les outils et modèles pour le code
✅ **Sources françaises** : CERT-FR, sites d'emploi FR
✅ **Moins de bruit** : Top 5 au lieu de liste exhaustive
✅ **Focus métier** : Orienté développement web

## 🔧 Pour personnaliser davantage

### Modifier les mots-clés IA
Éditez `bot/collectors/ai_collector.py` :
```python
DEV_KEYWORDS = [
    "votremotcle",
    # ...
]
```

### Ajouter/retirer des sources RSS
Éditez les fichiers `bot/collectors/*_collector.py` :
```python
feeds = {
    "Nouvelle Source": "https://example.com/rss",
}
```

### Changer le nombre d'articles affichés
Éditez `bot/collectors/base.py` ou les collecteurs individuels :
```python
top_articles = articles[:3]  # Au lieu de [:5]
```

---

_Bot configuré pour les développeurs web francophones_ 🇫🇷
