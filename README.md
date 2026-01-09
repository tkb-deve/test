# BTC Price History Downloader

Skrypt do pobierania najdłuższej dostępnej historii cen Bitcoin dla interwałów 15 minut i 1 godzina.

## Funkcje

- ✅ Pobiera kompletną historię cen BTC od 2017 roku (początek danych Binance)
- ✅ Obsługuje interwały: **15 minut** i **1 godzina**
- ✅ Dane OHLCV: Open, High, Low, Close, Volume
- ✅ Dodatkowe dane: liczba transakcji, wolumen kupna przez takerow, itp.
- ✅ Automatyczna paginacja - pobiera wszystkie dostępne dane
- ✅ Zapis do plików CSV
- ✅ Nie wymaga klucza API (publiczne API Binance)

## Wymagania

```bash
pip install -r requirements.txt
```

Lub ręcznie:
```bash
pip install requests pandas
```

## Użycie

```bash
python btc_price_history.py
```

Skrypt automatycznie:
1. Pobierze wszystkie dostępne dane dla BTC/USDT
2. Zapisze dane do plików CSV:
   - `btc_usdt_15m_history.csv` - dane 15-minutowe
   - `btc_usdt_1h_history.csv` - dane godzinowe

## Struktura danych CSV

Każdy plik zawiera następujące kolumny:

| Kolumna | Opis |
|---------|------|
| `timestamp` | Data i czas otwarcia świecy |
| `open` | Cena otwarcia |
| `high` | Najwyższa cena |
| `low` | Najniższa cena |
| `close` | Cena zamknięcia |
| `volume` | Wolumen w BTC |
| `close_time` | Data i czas zamknięcia świecy |
| `quote_volume` | Wolumen w USDT |
| `trades` | Liczba transakcji |
| `taker_buy_base` | Wolumen kupna przez takerow (BTC) |
| `taker_buy_quote` | Wolumen kupna przez takerow (USDT) |

## Przykładowe statystyki

Po pobraniu skrypt wyświetla:
- Zakres dat
- Liczbę pobranych rekordów
- Najniższą i najwyższą cenę
- Średnią cenę zamknięcia
- Łączny wolumen

## Źródło danych

Dane pochodzą z Binance API (publiczne, bez wymaganej rejestracji):
- Symbol: BTC/USDT
- Historia od: 17 sierpnia 2017
- Aktualizacja: do chwili bieżącej

## Limitacja

Skrypt automatycznie przestrzega limitów API Binance:
- 1000 rekordów na zapytanie
- Opóźnienie 0.5s między zapytaniami
