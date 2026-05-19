# Turing Makinesi ile Araç Plaka Formatı Tanıyıcı
# Hazırlayan: Saad Mohammed Abderezak
# Tanınan format: NNLLNNN  (N = rakam, L = büyük harf)

DIGITS = set("0123456789")
LETTERS = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
BLANK = "_"


def symbol_type(ch):
    """Okunan sembolün türünü belirler."""
    if ch in DIGITS:
        return "DIGIT"
    if ch in LETTERS:
        return "LETTER"
    if ch == BLANK:
        return "BLANK"
    return "OTHER"


class PlateRecognizerTM:
    def __init__(self, text):
        self.tape = list(text) + [BLANK]
        self.head = 0
        self.state = "q0"
        self.step = 1

        # Geçiş fonksiyonu: (mevcut durum, sembol türü) -> yeni durum
        self.transitions = {
            ("q0", "DIGIT"): "q1",
            ("q1", "DIGIT"): "q2",
            ("q2", "LETTER"): "q3",
            ("q3", "LETTER"): "q4",
            ("q4", "DIGIT"): "q5",
            ("q5", "DIGIT"): "q6",
            ("q6", "DIGIT"): "q7",
            ("q7", "BLANK"): "q_accept",
        }

    def show_step(self, read_symbol, next_state):
        print(f"Adım: {self.step}")
        print(f"Mevcut durum: {self.state}")
        print(f"Okunan sembol: {read_symbol}")
        print(f"Yazılan sembol: {read_symbol}")
        print("Kafa hareketi: R")
        print("Bant:", "".join(self.tape))
        print(" " * (6 + self.head) + "^")
        print(f"Yeni durum: {next_state}")
        print("-" * 45)

    def run(self):
        print("Başlangıç bandı:", "".join(self.tape))
        print("-" * 45)

        while self.state not in ["q_accept", "q_reject"]:
            read_symbol = self.tape[self.head]
            kind = symbol_type(read_symbol)
            next_state = self.transitions.get((self.state, kind), "q_reject")

            self.show_step(read_symbol, next_state)

            self.state = next_state
            self.step += 1

            if self.state not in ["q_accept", "q_reject"]:
                self.head += 1

        if self.state == "q_accept":
            print("Sonuç: KABUL")
        else:
            print("Sonuç: RED")


if __name__ == "__main__":
    plaka = input("Plaka giriniz: ").strip()
    machine = PlateRecognizerTM(plaka)
    machine.run()
