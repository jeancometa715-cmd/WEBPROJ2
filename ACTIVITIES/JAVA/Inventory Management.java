
import java.util.ArrayList;

class Product {
    String name;
    int quantity;
    double price;

    Product(String name, int quantity, double price) {
        this.name = name;
        this.quantity = quantity;
        this.price = price;
    }

    void display() {
        System.out.println(
            name + " | Stock: " + quantity + " | Price: ₱" + price
        );
    }
}

public class Inventory {
    public static void main(String[] args) {
        ArrayList<Product> products = new ArrayList<>();

        products.add(new Product("Laptop", 5, 25000));
        products.add(new Product("Mouse", 20, 350));
        products.add(new Product("Keyboard", 10, 750));

        System.out.println("===== INVENTORY =====");

        for (Product product : products) {
            product.display();
        }
    }
}
