#!/bin/bash
# Script d'arrêt du Bot de Veille

cd "$(dirname "$0")"

if [ ! -f bot.pid ]; then
    echo "❌ Aucun bot en cours d'exécution"
    exit 1
fi

PID=$(cat bot.pid)

if ps -p $PID > /dev/null 2>&1; then
    kill $PID
    echo "🛑 Bot arrêté (PID: $PID)"
    rm bot.pid
else
    echo "❌ Le bot (PID: $PID) n'est plus en cours d'exécution"
    rm bot.pid
fi
