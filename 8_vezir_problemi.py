import random

"""
N-Vezir Problemi: N x N'lik bir satranç tahtasına N adet vezirin birbirlerini tehdit etmeyecek şekilde yerleştirilmesi.
Bu çözüm, Min-Conflicts heuristik algoritmasını kullanarak problemi çözer.
Min-Conflicts algoritması, mevcut durumdaki çakışmaları minimize etmeye çalışır ve genellikle büyük N değerleri için etkili sonuçlar verir.
"""


def get_conflicts(state, col, row):
    """
    Belirli bir (col, row) konumuna yerleştirilen vezirin
    diğer vezirlerle çakışma sayısını döndürür.
    """
    conflicts = 0
    n = len(state)
    for c in range(n):
        if c == col:
            continue
        r = state[c]
        if r == -1:  # Henüz yerleştirilmemiş sütunları atla
            continue
        if r == row or abs(r - row) == abs(c - col):
            conflicts += 1
    return conflicts


"""
Çakışma tablosu, her sütundaki vezirin mevcut konumunda kaç çakışma olduğunu gösterir. 
Bu tablo, Min-Conflicts algoritmasının hızlı bir şekilde hangi sütunların çakışma yarattığını belirlemesine yardımcı olur.
"""


def build_conflict_table(state):
    n = len(state)
    return [get_conflicts(state, col, state[col]) for col in range(n)]


def smart_initial_state(n):
    """
    Greedy başlangıç: Her sütuna sırayla, o ana kadar en az çakışma
    yaratan satırı atar.
    """
    state = [-1] * n
    for col in range(n):
        min_c = float("inf")
        best = []
        for row in range(n):
            c = get_conflicts(state, col, row)
            if c < min_c:
                min_c = c
                best = [row]
            elif c == min_c:
                best.append(row)
        state[col] = random.choice(best)
    return state


"""
Min-Conflicts algoritması, mevcut durumdaki çakışmaları minimize etmeye çalışır.
1. Başlangıçta, akıllı bir şekilde oluşturulmuş bir durumla başlar.
2. Her adımda, çakışma yaratan sütunlardan rastgele birini seçer.
3. Seçilen sütun için, o sütuna yerleştirilen vezirin çakışmalarını minimize eden satırları belirler.
4. Eğer mevcut konumun çakışması, en iyi alternatiflerden daha fazlaysa, mevcut konumu da değerlendirmeye alır.
5. Rastgele seçilen en iyi konuma veziri yerleştirir ve çakışma tablosunu günceller.
6. Çözüm bulunana kadar veya maksimum adım sayısına ulaşılana kadar devam eder.
"""


def min_conflicts(n, max_steps=None):
    """
    Min-Conflicts heuristik algoritması ile N-Vezir çözücüsü.
    """
    if max_steps is None:
        max_steps = max(1000, n * 50)

    state = smart_initial_state(n)
    conflict_table = build_conflict_table(state)

    for step in range(max_steps):
        conflicted_cols = [col for col in range(n) if conflict_table[col] > 0]

        if not conflicted_cols:
            return state, step

        col = random.choice(conflicted_cols)
        current_row = state[col]

        min_c = float("inf")
        best_rows = []

        for row in range(n):
            if row == current_row:
                continue
            c = get_conflicts(state, col, row)
            if c < min_c:
                min_c = c
                best_rows = [row]
            elif c == min_c:
                best_rows.append(row)

        current_conflicts = get_conflicts(state, col, current_row)
        if not best_rows or min_c > current_conflicts:
            best_rows = [current_row]

        new_row = random.choice(best_rows)
        state[col] = new_row

        for c in range(n):
            conflict_table[c] = get_conflicts(state, c, state[c])

    return None, max_steps


if __name__ == "__main__":
    N = 8
    MAX_RESTARTS = 10

    print(f"--- {N} Vezir Problemi Çözümü (Heuristic: Min-Conflicts) ---\n")

    solution = None
    total_steps = 0

    for attempt in range(1, MAX_RESTARTS + 1):
        sol, steps = min_conflicts(N)
        total_steps += steps
        if sol:
            solution = sol
            print(
                f"✅ Çözüm bulundu! (Deneme: {attempt}, İterasyon: {steps}, Toplam: {total_steps})"
            )
            break
        else:
            print(f"⚠️ Deneme {attempt}: Çözüm bulunamadı, yeniden başlatılıyor...")
    else:
        print(f"\n❌ {MAX_RESTARTS} denemede çözüm bulunamadı.")

    if solution:
        solution_1_indexed = [row + 1 for row in solution]
        print(f"Çözüm Dizisi (1-indeksli): {solution_1_indexed}\n")

        print("Tahta Görünümü (♛ = Vezir, · = Boş):")
        print("  " + "  ".join(str(c + 1) for c in range(N)))
        for row in range(N):
            line = f"{row + 1} "
            for col in range(N):
                line += " ♛  " if solution[col] == row else " ·  "
            print(line)
