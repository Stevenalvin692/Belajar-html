public class PersegiPanjang {
    // atribut
    double panjang;
    double lebar;

    // constructor
    public PersegiPanjang(double panjang, double lebar) {
        this.panjang = panjang;
        this.lebar = lebar;
    }

    // method untuk menghitung luas
    public double hitungLuas() {
        return panjang * lebar;
    }
}