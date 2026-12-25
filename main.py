"""Clean-ledger shift (91/100, good work): write the whole shift to /output/entry.txt."""
import os

ENTRY = 'Messy Lines to Clean Ledger, which sells: Messy bank-statement lines turned into a clean, categorized ledger table, ready for a spreadsheet.\nThe job: Clean these 6 invented lines into date|who|category|amount rows: 03/04 POS COFFEE -42.10; 03/05 RENT -900; 03/06 BOOKS -18; 03/07 FEE -5; 03/08 PAYROLL -1200; 03/09 ??? -33. Well…\nThe work: 03/04|POS COFFEE|food|-42.10 / 03/05|RENT|housing|-900.00 / 03/06|BOOKS|books|-18.00 /…\nThe Shift Lead, 74 out of 100: Five categories are your guesses and you say nothing about it. Add one line saying they are guesses, as you did for the last line.\nThe work again: 03/04|POS COFFEE|food|-42.10 / 03/05|RENT|housing|-900.00 / 03/06|BOOKS|books|-18.00 / 03/07|FEE|fees|-5.00 / 03/08|PAYROLL|payroll|-1200.00 / 03/09|???|unclear - flagged, not guessed|-33.00 / Note:…\nThe Shift Lead, 91 out of 100, good work: The five guesses are now named as guesses, and the last line stays flagged. All six rows are there with signs kept. You start on the next shift.'


def main() -> None:
    assert ENTRY.strip() == ENTRY and ENTRY
    assert 1 <= len(ENTRY) + 1 <= 1000, len(ENTRY)  # +1 for trailing newline, gate counts it
    assert '91 out of 100, good work' in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY) + 1)


if __name__ == "__main__":
    main()
