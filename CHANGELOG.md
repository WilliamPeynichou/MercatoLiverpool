# 📝 Changelog - Bot de Veille Technologique

## Version 2.0 - 04/02/2026

### ✨ Nouvelles fonctionnalités

#### 🇫🇷 Rapport 100% en français
- Tous les messages et rapports sont maintenant en français
- Ton convivial et professionnel
- Vocabulaire adapté au public francophone

#### 📊 Synthèses intelligentes
- **Top 5 articles** par catégorie au lieu de tous les articles
- **Résumé global** au début du rapport avec statistiques
- **Synthèse par catégorie** : "En bref" avec nombre d'articles et niveau d'activité
- Résumés d'articles limités à 150 caractères pour une lecture rapide

#### 🎯 Rapport digeste et structuré
- Format optimisé pour une lecture facile sur Discord
- Liens cliquables directement dans les articles
- Informations essentielles mises en avant
- Séparation claire entre les sections

#### 💡 Messages améliorés
- Commande `!aide` restructurée et plus complète
- Messages d'accueil chaleureux
- Conseils et astuces d'utilisation
- Émojis pertinents pour une meilleure lisibilité

### 🔧 Améliorations techniques

#### Compatibilité Python 3.9
- Code adapté pour Python 3.9.6
- Remplacement de la syntaxe `type | None` par `Optional[type]`
- Utilisation de `List[]` et `Dict[]` au lieu de `list[]` et `dict[]`

#### Scripts de gestion
- `start_bot.sh` - Démarrage facile du bot
- `stop_bot.sh` - Arrêt propre du bot
- `status_bot.sh` - Vérification de l'état du bot

### 📦 Structure du rapport

```
📰 Veille Technologique Hebdomadaire
├── 📅 Date de la semaine
├── 👋 Message d'accueil
├── 📊 Résumé global (statistiques)
├── 🤖 Intelligence Artificielle
│   ├── 🔍 En bref (synthèse)
│   └── 📌 Top 5 articles
├── ⚙️ Frameworks & Développement Web
│   ├── 🔍 En bref
│   └── 📌 Top 5 articles
├── 🔒 Sécurité Web
│   ├── 🔍 En bref
│   └── 📌 Top 5 articles
├── 💼 Marché de l'Emploi Web France
│   ├── 🔍 En bref
│   └── 📌 Top 5 articles
└── 🤖 Pied de page (info + commandes)
```

### 🚀 Déploiement

Le bot fonctionne maintenant **en local** (sans Docker) pour éviter les problèmes de réseau rencontrés avec Docker Desktop sur macOS.

### 📋 Commandes disponibles

| Commande | Description |
|----------|-------------|
| `!veille` | Génère un rapport immédiat avec synthèses |
| `!status` | Affiche le statut et prochain rapport |
| `!aide` | Affiche l'aide complète en français |

### ⏰ Planification

- **Rapport automatique** : Chaque lundi à 11h00 (heure de Paris)
- **Format** : Top 5 articles par catégorie avec synthèses
- **Langue** : 100% français

---

_Bot de Veille Technologique - Votre assistant pour rester à jour sur l'actualité tech_
