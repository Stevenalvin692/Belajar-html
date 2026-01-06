import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        
        // input dari user
        System.out.print("Masukkan panjang: ");
        double panjang = input.nextDouble();
        
        System.out.print("Masukkan lebar: ");
        double lebar = input.nextDouble();
        
        PersegiPanjang pp = new PersegiPanjang(panjang, lebar);
        // membuat object PersegiPanjang

        // menampilkan hasil luas
        System.out.println("Luas Persegi Panjang = " + pp.hitungLuas());
    }
}