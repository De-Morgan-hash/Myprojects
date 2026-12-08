import java.io.File;
import java.io.IOException;

public class Main {
    public static void main(String[] args) {
        try {
            File file = new File("student.txt");
            if (file.createNewFile()) {
                System.out.printf("%s, %s \n", file.getName(), file.getAbsolutePath());
            } else {
                System.out.println("File already xists");
            }
        } catch (IOException e) {
            System.out.println("An error occurred! " + e.getMessage());
        }
    }
}
