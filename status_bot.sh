#!/bin/bash
# Script de statut du Bot de Veille

cd "$(dirname "$0")"

if [ ! -f bot.pid ]; then
    echo "❌ Bot non démarré"
    exit 1
fi

PID=$(cat bot.pid)

if ps -p $PID > /dev/null 2>&1; then
    echo "✅ Bot en cours d'exécution (PID: $PID)"
    echo ""
    echo "📊 Informations du processus:"
    ps -p $PID -o pid,ppid,%cpu,%mem,etime,cmd
    echo ""
    echo "📝 Dernières lignes des logs:"
    tail -10 bot.log
else
    echo "❌ Le bot (PID: $PID) n'est plus en cours d'exécution"
    rm bot.pid
fi
