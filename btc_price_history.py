#!/usr/bin/env python3
"""
Skrypt do pobierania najdłuższej historii cen BTC
Pobiera dane OHLCV (Open, High, Low, Close, Volume) dla interwałów 15m i 1h
Używa API Binance (darmowe, bez wymaganego klucza API)
"""

import requests
import pandas as pd
from datetime import datetime
import time
import sys

class BinanceBTCHistoryDownloader:
    def __init__(self):
        self.base_url = "https://api.binance.com/api/v3/klines"
        self.symbol = "BTCUSDT"

    def download_data(self, interval, start_date=None, end_date=None):
        """
        Pobiera dane historyczne dla określonego interwału

        Args:
            interval: '15m' lub '1h'
            start_date: data początkowa (timestamp w ms lub None dla maksymalnej historii)
            end_date: data końcowa (timestamp w ms lub None dla aktualnej daty)
        """
        print(f"\n{'='*60}")
        print(f"Pobieranie danych BTC dla interwału: {interval}")
        print(f"{'='*60}")

        all_data = []
        limit = 1000  # maksymalna liczba wyników na zapytanie

        # Jeśli nie podano daty początkowej, zacznij od najstarszej dostępnej (2017-08-17 dla Binance)
        if start_date is None:
            start_date = int(datetime(2017, 8, 17).timestamp() * 1000)

        if end_date is None:
            end_date = int(datetime.now().timestamp() * 1000)

        current_start = start_date
        batch_num = 0

        while current_start < end_date:
            batch_num += 1
            params = {
                'symbol': self.symbol,
                'interval': interval,
                'startTime': current_start,
                'endTime': end_date,
                'limit': limit
            }

            try:
                response = requests.get(self.base_url, params=params, timeout=30)
                response.raise_for_status()
                data = response.json()

                if not data:
                    break

                all_data.extend(data)

                # Aktualizuj timestamp dla następnego zapytania
                current_start = data[-1][0] + 1

                # Wyświetl postęp
                last_date = datetime.fromtimestamp(data[-1][0] / 1000)
                print(f"Batch {batch_num}: Pobrano {len(data)} rekordów. "
                      f"Ostatnia data: {last_date.strftime('%Y-%m-%d %H:%M:%S')} "
                      f"(Łącznie: {len(all_data)} rekordów)")

                # Poczekaj trochę, aby nie przekroczyć limitów API
                time.sleep(0.5)

            except requests.exceptions.RequestException as e:
                print(f"Błąd podczas pobierania danych: {e}")
                if all_data:
                    print("Zapisuję pobrane dane przed przerwaniem...")
                    break
                else:
                    raise

        return all_data

    def process_data(self, raw_data):
        """
        Przetwarza surowe dane z API na DataFrame
        """
        df = pd.DataFrame(raw_data, columns=[
            'timestamp', 'open', 'high', 'low', 'close', 'volume',
            'close_time', 'quote_volume', 'trades', 'taker_buy_base',
            'taker_buy_quote', 'ignore'
        ])

        # Konwersja typów danych
        df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
        df['close_time'] = pd.to_datetime(df['close_time'], unit='ms')

        numeric_columns = ['open', 'high', 'low', 'close', 'volume',
                          'quote_volume', 'trades', 'taker_buy_base', 'taker_buy_quote']
        for col in numeric_columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

        return df

    def save_to_csv(self, df, interval):
        """
        Zapisuje dane do pliku CSV
        """
        filename = f"btc_usdt_{interval}_history.csv"
        df.to_csv(filename, index=False)
        print(f"\n✓ Dane zapisane do pliku: {filename}")
        print(f"✓ Liczba rekordów: {len(df)}")
        print(f"✓ Okres danych: {df['timestamp'].min()} do {df['timestamp'].max()}")
        print(f"✓ Kolumny: {', '.join(df.columns)}")

        # Wyświetl statystyki
        print(f"\nStatystyki cenowe:")
        print(f"  Najniższa cena: ${df['low'].min():.2f}")
        print(f"  Najwyższa cena: ${df['high'].max():.2f}")
        print(f"  Średnia cena zamknięcia: ${df['close'].mean():.2f}")
        print(f"  Łączny wolumen: {df['volume'].sum():.2f} BTC")

        return filename

def main():
    print("="*60)
    print("BTC PRICE HISTORY DOWNLOADER")
    print("Pobieranie najdłuższej dostępnej historii cen BTC z Binance")
    print("="*60)

    downloader = BinanceBTCHistoryDownloader()

    intervals = ['15m', '1h']

    for interval in intervals:
        try:
            print(f"\n\nRozpoczynam pobieranie dla interwału {interval}...")

            # Pobierz dane
            raw_data = downloader.download_data(interval)

            if not raw_data:
                print(f"Brak danych dla interwału {interval}")
                continue

            # Przetwórz dane
            df = downloader.process_data(raw_data)

            # Zapisz do CSV
            downloader.save_to_csv(df, interval)

        except Exception as e:
            print(f"\n✗ Błąd podczas przetwarzania interwału {interval}: {e}")
            import traceback
            traceback.print_exc()

    print("\n" + "="*60)
    print("ZAKOŃCZONO POBIERANIE DANYCH")
    print("="*60)

if __name__ == "__main__":
    main()
