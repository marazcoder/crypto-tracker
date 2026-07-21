#!/usr/bin/env python3
"""Cryptocurrency Tracker - Kripto Para Takip Aracı"""
import sys, json, urllib.request

class CryptoTracker:
    def get_prices(self, coins='bitcoin,ethereum,dogecoin', currency='usd'):
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={coins}&vs_currencies={currency}&include_24hr_change=true&include_market_cap=true"
        req = urllib.request.Request(url, headers={'User-Agent': 'CryptoTracker/1.0'})
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                return json.loads(resp.read())
        except Exception as e:
            print(f"  \033[91mHata: {e}\033[0m")
            return None

    def get_top(self, limit=10):
        url = f"https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc&per_page={limit}"
        req = urllib.request.Request(url, headers={'User-Agent': 'CryptoTracker/1.0'})
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                return json.loads(resp.read())
        except Exception as e:
            print(f"  \033[91mHata: {e}\033[0m")
            return None

    def show_prices(self, coins='bitcoin,ethereum,dogecoin'):
        data = self.get_prices(coins)
        if not data: return
        print(f"\n  \033[1mKRİPTO PARA FİYATLARI\033[0m")
        print(f"  {'-'*50}")
        print(f"  {'Coin':<15} {'Fiyat':<15} {'24s Değişim':<15} {'Piyasa D.'}")
        print(f"  {'-'*50}")
        for coin, info in data.items():
            price = info.get('usd', 0)
            change = info.get('usd_24h_change', 0) or 0
            mcap = info.get('usd_market_cap', 0)
            color = '\033[92m' if change >= 0 else '\033[91m'
            sign = '+' if change >= 0 else ''
            print(f"  {coin.upper():<15} ${price:>12,.2f} {color}{sign}{change:.2f}%\033[0m  ${mcap:>15,.0f}")

    def show_top(self, limit=10):
        data = self.get_top(limit)
        if not data: return
        print(f"\n  \033[1mEN DEĞERLİ KRİPTO PARALAR\033[0m")
        print(f"  {'-'*70}")
        print(f"  {'#':<4} {'İsim':<15} {'Sembol':<8} {'Fiyat':<12} {'24s Değişim':<12} {'Piyasa D.'}")
        print(f"  {'-'*70}")
        for i, coin in enumerate(data, 1):
            price = coin.get('current_price', 0)
            change = coin.get('price_change_percentage_24h', 0) or 0
            mcap = coin.get('market_cap', 0)
            color = '\033[92m' if change >= 0 else '\033[91m'
            sign = '+' if change >= 0 else ''
            print(f"  {i:<4} {coin['name'][:15]:<15} {coin['symbol'].upper():<8} ${price:>10,.2f} {color}{sign}{change:.2f}%\033[0m  ${mcap:>12,.0f}")

def main():
    tracker = CryptoTracker()
    if len(sys.argv) < 2:
        print("  Kullanım: python tracker.py [prices|top]")
        print("  python tracker.py prices bitcoin,ethereum")
        print("  python tracker.py top 20")
        return

    cmd = sys.argv[1]
    if cmd == 'prices':
        coins = sys.argv[2] if len(sys.argv) > 2 else 'bitcoin,ethereum,dogecoin'
        tracker.show_prices(coins)
    elif cmd == 'top':
        limit = int(sys.argv[2]) if len(sys.argv) > 2 else 10
        tracker.show_top(limit)
    else:
        tracker.show_prices(cmd)

if __name__ == '__main__': main()
