
import javax.swing.*;
import java.awt.*;
import java.io.*;

public class BloggingPlatform extends JFrame {

    JTextField titleField;
    JTextArea contentArea;
    JTextArea blogDisplay;

    public BloggingPlatform() {
        setTitle("Blogging Platform");
        setSize(600, 550);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null);

        JPanel panel = new JPanel(new BorderLayout(10, 10));
        panel.setBorder(BorderFactory.createEmptyBorder(15, 15, 15, 15));

        JLabel heading = new JLabel("MY BLOGGING PLATFORM");
        heading.setFont(new Font("Arial", Font.BOLD, 22));

        titleField = new JTextField();
        titleField.setBorder(BorderFactory.createTitledBorder("Blog Title"));

        contentArea = new JTextArea(5, 30);
        contentArea.setLineWrap(true);
        contentArea.setWrapStyleWord(true);

        JScrollPane contentScroll = new JScrollPane(contentArea);
        contentScroll.setBorder(
            BorderFactory.createTitledBorder("Blog Content")
        );

        JButton postButton = new JButton("Publish Blog");
        JButton viewButton = new JButton("View Saved Blogs");

        blogDisplay = new JTextArea();
        blogDisplay.setEditable(false);
        blogDisplay.setLineWrap(true);

        JScrollPane displayScroll = new JScrollPane(blogDisplay);

        JPanel topPanel = new JPanel(new GridLayout(2, 1, 5, 5));
        topPanel.add(heading);
        topPanel.add(titleField);

        JPanel buttonPanel = new JPanel();
        buttonPanel.add(postButton);
        buttonPanel.add(viewButton);

        panel.add(topPanel, BorderLayout.NORTH);
        panel.add(contentScroll, BorderLayout.CENTER);
        panel.add(buttonPanel, BorderLayout.SOUTH);

        add(panel, BorderLayout.NORTH);
        add(displayScroll, BorderLayout.CENTER);

        postButton.addActionListener(e -> publishBlog());
        viewButton.addActionListener(e -> viewBlogs());

        setVisible(true);
    }

    void publishBlog() {
        String title = titleField.getText();
        String content = contentArea.getText();

        if (title.isEmpty() || content.isEmpty()) {
            JOptionPane.showMessageDialog(this,
                "Please complete all fields.");
            return;
        }

        try (FileWriter writer = new FileWriter("blogs.txt", true)) {
            writer.write("TITLE: " + title + "\n");
            writer.write("CONTENT: " + content + "\n");
            writer.write("-------------------------\n");

            JOptionPane.showMessageDialog(this,
                "Blog published successfully!");

            titleField.setText("");
            contentArea.setText("");

        } catch (IOException ex) {
            JOptionPane.showMessageDialog(this,
                "Error saving blog: " + ex.getMessage());
        }
    }

    void viewBlogs() {
        blogDisplay.setText("");

        try (BufferedReader reader =
            new BufferedReader(new FileReader("blogs.txt"))) {

            String line;

            while ((line = reader.readLine()) != null) {
                blogDisplay.append(line + "\n");
            }

        } catch (IOException ex) {
            blogDisplay.setText("No saved blogs found.");
        }
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(() ->
            new BloggingPlatform()
        );
    }
}
