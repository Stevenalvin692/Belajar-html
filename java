public class Main {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        // Input default (bisa kamu ubah sesuai kebutuhan)
        String jenisKendaraan = "motor"; // pilihan: mobil / motor / truck
        int jamParkir = 5;               // lama parkir dalam jam
        double uangBayar = 20000;        // uang yang dibayarkan

        double biayaAwal = 0;

        // Hitung biaya awal
        if (jenisKendaraan.equalsIgnoreCase("mobil")) {
            biayaAwal = 5000;
        } else if (jenisKendaraan.equalsIgnoreCase("motor")) {
            biayaAwal = 3000;
        } else if (jenisKendaraan.equalsIgnoreCase("truck")) {
            biayaAwal = 8000;
        } else {
            System.out.println("Jenis kendaraan tidak dikenali!");
            return;
        }

        double totalBayar = biayaAwal * jamParkir;
        double diskon = 0;

        if (jamParkir > 7) {
            diskon = totalBayar * 0.1;
        } else if (jamParkir > 4) {
            diskon = totalBayar * 0.05;
        }

        double totalAkhir = totalBayar - diskon;
        double kembalian = uangBayar - totalAkhir;

        // Output
        System.out.println("===== SISTEM PEMBAYARAN PARKIR =====");
        System.out.println("Jenis Kendaraan : " + jenisKendaraan);
        System.out.println("Lama Parkir     : " + jamParkir + " jam");
        System.out.println("Biaya Awal      : Rp " + biayaAwal);
        System.out.println("Total Bayar     : Rp " + totalBayar);
        System.out.println("Diskon          : Rp " + diskon);
        System.out.println("Total Akhir     : Rp " + totalAkhir);
        System.out.println("Uang Bayar      : Rp " + uangBayar);

        if (uangBayar >= totalAkhir) {
            System.out.println("Kembalian       : Rp " + kembalian);
            System.out.println("Transaksi berhasil!");
        } else {
            System.out.println("Uang tidak cukup! Kurang Rp " + (totalAkhir - uangBayar));
        }
    }
}