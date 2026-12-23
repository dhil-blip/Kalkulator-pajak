# Kalkulator Pajak Terpadu (Android) - Project UTS Pemrograman Dasar, UIN Salatiga 2026
import flet as ft

# nama: (tarif simulasi, deskripsi)
DATA_PAJAK = {
    "Pajak Transaksi": (0.11, "Simulasi pajak atas transaksi barang atau usaha."),
    "Pajak Jasa": (0.05, "Simulasi pajak atas layanan atau jasa."),
    "Pajak Penghasilan": (0.10, "Simulasi pajak atas penghasilan."),
}


def rupiah(angka):
    """Mengubah angka menjadi format Rupiah."""
    return "Rp" + f"{angka:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def baca_nominal(teks):
    """Membaca input seperti 1500000, 1.500.000, atau 1.500,50."""
    try:
        return float((teks or "").strip().replace(".", "").replace(",", "."))
    except ValueError:
        return 0.0


def main(page: ft.Page):
    page.title = "Kalkulator Pajak"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.theme = ft.Theme(color_scheme_seed="#1e40af")
    page.scroll = ft.ScrollMode.AUTO

    riwayat = []  # (nama, jenis, nilai, pajak, total)

    nama = ft.TextField(label="Nama Pengguna (opsional)")
    jenis = ft.Dropdown(
        label="Jenis Pajak",
        value="Pajak Transaksi",
        options=[ft.DropdownOption(key=k, text=f"{k} ({v[0]:.0%})") for k, v in DATA_PAJAK.items()],
    )
    nilai = ft.TextField(label="Nilai Dasar (Rupiah)", keyboard_type=ft.KeyboardType.NUMBER)
    hasil = ft.Text(size=16)
    ringkasan = ft.Text()
    daftar = ft.Column()

    def tampilkan_riwayat():
        ringkasan.value = (
            f"Jumlah perhitungan: {len(riwayat)}\n"
            f"Akumulasi pajak: {rupiah(sum(x[3] for x in riwayat))}\n"
            f"Total setelah pajak: {rupiah(sum(x[4] for x in riwayat))}"
        )
        daftar.controls = [
            ft.ListTile(title=ft.Text(f"{j}: {rupiah(t)}"), subtitle=ft.Text(f"{n} · dasar {rupiah(v)}"))
            for n, j, v, p, t in reversed(riwayat)
        ]

    def hitung(e):
        angka = baca_nominal(nilai.value)
        if not 0 < angka < float("inf"):
            hasil.value = "Nilai dasar harus berupa angka lebih besar dari 0."
        else:
            tarif, _ = DATA_PAJAK[jenis.value]
            pajak = angka * tarif
            riwayat.append((nama.value.strip() or "Pengguna", jenis.value, angka, pajak, angka + pajak))
            hasil.value = (
                f"Nilai dasar: {rupiah(angka)}\n"
                f"Pajak ({tarif:.0%}): {rupiah(pajak)}\n"
                f"TOTAL: {rupiah(angka + pajak)}"
            )
            tampilkan_riwayat()
        page.update()

    def reset(e):
        nama.value, nilai.value, hasil.value = "", "", ""
        jenis.value = "Pajak Transaksi"
        page.update()

    def hapus(e):
        riwayat.clear()
        tampilkan_riwayat()
        page.update()

    tampilkan_riwayat()
    page.add(
        ft.SafeArea(
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[
                    ft.Text("Kalkulator Pajak Terpadu", size=24, weight=ft.FontWeight.BOLD),
                    nama,
                    jenis,
                    nilai,
                    ft.Row([ft.FilledButton("HITUNG PAJAK", on_click=hitung),
                            ft.OutlinedButton("Reset", on_click=reset)]),
                    hasil,
                    ft.Divider(),
                    ft.Text("Riwayat", size=18, weight=ft.FontWeight.BOLD),
                    ringkasan,
                    daftar,
                    ft.TextButton("Hapus Riwayat", on_click=hapus),
                    ft.Text("Tarif 11%, 5%, dan 10% adalah tarif simulasi pembelajaran, bukan tarif resmi.", size=11),
                ],
            )
        )
    )


ft.run(main)
