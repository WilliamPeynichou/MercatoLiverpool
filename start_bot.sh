#!/bin/bash
# Script de lancement du Bot de Veille

cd "$(dirname "$0")"

# Vérifier si le bot tourne déjà
if [ -f bot.pid ]; then
    PID=$(cat bot.pid)
    if ps -p $PID > /dev/null 2>&1; then
        echo "⚠️  Le bot tourne déjà (PID: $PID)"
        echo "Utilisez ./stop_bot.sh pour l'arrêter d'abord"
        exit 1
    fi
fi

# Activer l'environnement virtuel
source venv/bin/activate

# Lancer le bot en arrière-plan
nohup python run.py > bot.log 2>&1 &
echo $! > bot.pid

echo "🤖 Bot de Veille démarré !"
echo "📋 PID: $(cat bot.pid)"
echo "📝 Logs: tail -f bot.log"
echo ""
echo "Commandes utiles:"
echo "  - Voir les logs: tail -f bot.log"
echo "  - Arrêter le bot: ./stop_bot.sh"
echo "  - Statut du bot: ./status_bot.sh"
