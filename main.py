import os

TEXT = """MIDNIGHT PANTRY NOODLES - serves 1, ready in 12 minutes

INGREDIENTS (exact ratios)
- 100 g dried spaghetti or instant noodles
- 200 g canned chopped tomatoes (half a 400 g tin)
- 80 g canned tuna in oil, drained (keep 15 ml oil)
- 40 g frozen peas
- 20 g grated hard cheese
- 5 g garlic powder, 3 g chilli flakes, 3 g salt
- 10 ml soy sauce, 5 g sugar

METHOD
1. Boil pasta in 1 litre of salted water for 8 minutes; add peas for the last 2 minutes.
2. Meanwhile warm the tuna oil, stir in garlic powder and chilli flakes for 30 seconds, then add tomatoes, soy sauce and sugar. Simmer 5 minutes.
3. Drain pasta, saving 120 ml cooking water. Toss pasta and peas through the sauce with 60 ml of it until glossy.
4. Fold in tuna in big flakes, shower over cheese, eat from the pan.

PRO TIP: Starchy pasta water is the sauce - add 30 ml at a time and stop the second the noodles shine; one splash too many makes soup."""

def main():
    try:
        os.makedirs('/output', exist_ok=True)
        with open('/output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(TEXT)
    except OSError:
        os.makedirs('output', exist_ok=True)
        with open(os.path.join('output', 'entry.txt'), 'w', encoding='utf-8') as f:
            f.write(TEXT)
    print(TEXT)
    print('--- chars:', len(TEXT))

if __name__ == '__main__':
    main()
