# 🤖 Bot Discord de Veille Technologique

Bot Discord automatisé qui effectue une veille hebdomadaire sur 4 thématiques clés et envoie un rapport détaillé chaque lundi à 10h.

## 📰 Catégories surveillées

| Catégorie | Sources |
|-----------|---------|
| 🤖 **Intelligence Artificielle** | OpenAI, Google AI, Hugging Face, Anthropic, DeepMind, MIT Tech Review, The Verge AI, VentureBeat |
| ⚙️ **Frameworks & Dev Web** | React, Next.js, Vue.js, Angular, Svelte, Node.js, Deno, CSS Tricks, Smashing Magazine, MDN |
| 🔒 **Sécurité Web** | The Hacker News, Krebs on Security, CERT-FR, OWASP, Bleeping Computer, PortSwigger |
| 💼 **Marché Emploi Web France** | Journal du Net, BlogDuModérateur, FrenchWeb, Maddyness + scraping de job boards |

## ⚡ Fonctionnalités

- **Rapport automatique** chaque lundi à 10h (configurable)
- **Multi-messages** : les rapports longs sont découpés automatiquement (limite Discord de 2000 caractères)
- **Commandes manuelles** pour déclencher un rapport à la demande
- **Collecte asynchrone** de toutes les sources en parallèle
- **Scraping intelligent** des job boards pour des stats en temps réel

## 🚀 Installation

### Prérequis

- Python 3.12+ (ou Docker)
- Un bot Discord créé sur [Discord Developer Portal](https://discord.com/developers/applications)

### 1. Créer le bot Discord

1. Aller sur [Discord Developer Portal](https://discord.com/developers/applications)
2. Cliquer sur **New Application** → donner un nom
3. Aller dans **Bot** → cliquer sur **Reset Token** → copier le token
4. Activer **Message Content Intent** dans les Privileged Gateway Intents
5. Aller dans **OAuth2** → **URL Generator** :
   - Scopes : `bot`
   - Bot Permissions : `Send Messages`, `Read Message History`
6. Copier l'URL générée et inviter le bot sur votre serveur

### 2. Configuration

```bash
cp .env.example .env
```

Éditer `.env` avec vos valeurs :

```env
DISCORD_TOKEN=votre_token_ici
DISCORD_CHANNEL_ID=id_du_canal_ici
```

> **Trouver l'ID du canal** : Activer le mode développeur dans Discord (Paramètres → Avancés), puis clic droit sur le canal → Copier l'identifiant.

### 3. Lancer le bot

#### Avec Docker (recommandé)

```bash
docker compose up -d
```

Voir les logs :
```bash
docker compose logs -f
```

#### Sans Docker

```bash
pip install -r requirements.txt
python run.py
```

## 💬 Commandes

| Commande | Description |
|----------|-------------|
| `!veille` | Générer un rapport de veille immédiat |
| `!status` | Voir le statut du bot et la date du prochain rapport |
| `!aide` | Afficher l'aide des commandes |

## ⚙️ Configuration avancée

Variables d'environnement disponibles dans `.env` :

| Variable | Défaut | Description |
|----------|--------|-------------|
| `DISCORD_TOKEN` | — | Token du bot Discord (obligatoire) |
| `DISCORD_CHANNEL_ID` | — | ID du canal pour les rapports (obligatoire) |
| `TIMEZONE` | `Europe/Paris` | Fuseau horaire pour la planification |
| `SCHEDULE_DAY` | `mon` | Jour d'envoi (mon, tue, wed, thu, fri, sat, sun) |
| `SCHEDULE_HOUR` | `10` | Heure d'envoi (0-23) |
| `SCHEDULE_MINUTE` | `0` | Minute d'envoi (0-59) |
| `LOOKBACK_DAYS` | `7` | Nombre de jours de recul pour les articles |

## 🏗️ Architecture

```
bot/
├── __init__.py
├── main.py              # Point d'entrée, setup logging
├── config.py            # Configuration (variables d'env)
├── discord_bot.py       # Bot Discord, commandes, lifecycle
├── messenger.py         # Envoi multi-messages (split 2000 chars)
├── report.py            # Génération du rapport complet
├── scheduler.py         # Planification APScheduler (cron)
└── collectors/
    ├── __init__.py
    ├── base.py              # Classe abstraite BaseCollector (RSS)
    ├── ai_collector.py      # Veille IA
    ├── frameworks_collector.py  # Veille frameworks web
    ├── security_collector.py    # Veille sécurité web
    └── jobs_collector.py        # Veille marché emploi + scraping
```

## 📝 Licence

MIT
