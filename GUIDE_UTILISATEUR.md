# 📖 Guide d'utilisation - Bot de Veille Technologique

## 🎯 Qu'est-ce que c'est ?

Un bot Discord qui collecte automatiquement l'actualité technologique et génère des **synthèses claires et digestes en français** sur 4 catégories :

- 🤖 **Intelligence Artificielle**
- ⚙️ **Frameworks & Développement Web**
- 🔒 **Sécurité Web**
- 💼 **Marché de l'Emploi Web en France**

## 🚀 Utilisation sur Discord

### Commandes disponibles

#### `!veille`
Génère un rapport de veille immédiat avec :
- Résumé global de la semaine
- Top 5 articles par catégorie
- Synthèses courtes et claires
- Liens directs vers les articles

**Exemple :**
```
!veille
```

#### `!status`
Affiche le statut du bot et la date du prochain rapport automatique.

**Exemple :**
```
!status
```

#### `!aide`
Affiche l'aide complète du bot avec toutes les informations.

**Exemple :**
```
!aide
```

## 📊 Format du rapport

### Structure
1. **En-tête** : Date de la semaine et message d'accueil
2. **Résumé global** : Statistiques (nombre d'articles, sources, etc.)
3. **Par catégorie** :
   - 🔍 **En bref** : Synthèse rapide de l'activité
   - 📌 **Top 5 articles** avec :
     - Titre de l'article
     - 💡 Résumé court (max 150 caractères)
     - 🔗 Lien vers l'article
     - 📅 Date et source
4. **Pied de page** : Informations et rappel des commandes

### Exemple de catégorie

```
🤖 Intelligence Artificielle

📊 En bref : Cette semaine, 12 articles de 8 sources. Belle activité cette semaine.

📌 Articles principaux :

1. GPT-5 annoncé par OpenAI pour 2026
   💡 OpenAI dévoile sa feuille de route avec GPT-5, qui promet des capacités...
   🔗 [Lire l'article](https://example.com)
   📅 03/02/2026 • TechCrunch

2. ...
```

## ⏰ Rapports automatiques

- **Fréquence** : Chaque lundi à 11h00 (heure de Paris)
- **Contenu** : Synthèse de la semaine passée (7 jours)
- **Format** : Top 5 articles par catégorie
- **Livraison** : Dans le canal Discord configuré (#actu)

## 🔧 Gestion du bot (pour l'administrateur)

### Démarrer le bot
```bash
./start_bot.sh
```

### Arrêter le bot
```bash
./stop_bot.sh
```

### Voir le statut
```bash
./status_bot.sh
```

### Voir les logs en temps réel
```bash
tail -f bot.log
```

## 💡 Conseils d'utilisation

### Pour une lecture optimale

1. **Consultez le résumé global** en premier pour avoir une vue d'ensemble
2. **Lisez les synthèses "En bref"** de chaque catégorie
3. **Sélectionnez les articles** qui vous intéressent dans le Top 5
4. **Cliquez directement** sur les liens pour approfondir

### Fréquence recommandée

- **Rapport automatique** : Idéal pour un suivi hebdomadaire
- **Commande !veille** : Pour une mise à jour ponctuelle
- **Temps de lecture** : ~5-10 minutes pour un rapport complet

## 🎨 Personnalisation

Le bot est configurable via le fichier `.env` :

```env
# Planification
SCHEDULE_DAY=mon          # Jour (mon, tue, wed, thu, fri, sat, sun)
SCHEDULE_HOUR=11          # Heure (0-23)
SCHEDULE_MINUTE=0         # Minute (0-59)

# Période de collecte
LOOKBACK_DAYS=7           # Nombre de jours de recul
```

## 🆘 Support

### Le bot ne répond pas ?

1. Vérifiez qu'il est en ligne : `./status_bot.sh`
2. Consultez les logs : `tail -f bot.log`
3. Redémarrez si nécessaire : `./stop_bot.sh && ./start_bot.sh`

### Aucun article dans une catégorie ?

C'est normal si l'actualité est calme. Le bot affiche :
> _Aucune actualité cette semaine._

### Les rapports sont trop longs ?

Le bot limite déjà à 5 articles par catégorie. Si les messages Discord sont coupés, ils seront automatiquement découpés en plusieurs messages.

## 📚 Ressources

- **Logs** : `bot.log` - Historique complet
- **Configuration** : `.env` - Paramètres du bot
- **Changelog** : `CHANGELOG.md` - Historique des versions

---

_Bon veillage technologique ! 🚀_
