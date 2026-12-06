# Cerita Pendek Terbaik untuk Animasi AI (make.fun)
# Gate: /output/entry.txt is UTF-8 text of 1 to 1000 characters.
# Kriteria juri: paling orisinal, paling emosional, paling mudah divisualisasikan jadi animasi AI.

import os

ENTRY = "Setiap malam, Pak Darno memperbaiki lampu jalan di Gang Melati. Hanya satu lampu yang tak pernah ia biarkan padam: lampu di depan rumah Nara, gadis kecil yang tak bisa melihat. Nara tak pernah melihat cahayanya — tapi setiap lewat, ia berhenti sejenak di bawah lampu itu dan tersenyum. 'Hangat,' katanya. 'Lampunya hangat.' Suatu hari kota mengganti semua lampu gang dengan lampu baru yang terang dan dingin. Pak Darno pensiun minggu itu juga. Tapi malam pertama lampu baru menyala, Nara berhenti di bawahnya, mengerutkan kening. 'Lampunya dingin,' bisiknya. Tengah malam, Pak Darno memanjat tiang itu sekali lagi, mengganti lampu baru dengan bohlam tua terakhir dari tasnya. Pagi harinya Nara lewat, berhenti, dan tersenyum. 'Lampunya pulang,' katanya."


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
