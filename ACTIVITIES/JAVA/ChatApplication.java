
import javax.swing.*;
import java.awt.*;
import java.io.*;

public class ChatApplication extends JFrame {

    JTextArea chatArea;
    JTextField messageField;

    public ChatApplication() {
        setTitle("Chat Application");
        setSize(500, 550);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null);

        chatArea = new JTextArea();
        chatArea.setEditable(false);
        chatArea.setLineWrap(true);
        chatArea.setFont(new Font("Arial", Font.PLAIN, 14));

        JScrollPane scrollPane = new JScrollPane(chatArea);

        messageField = new JTextField();

        JButton sendButton = new JButton("Send");
        JButton clearButton = new JButton("Clear Chat");
        JButton loadButton = new JButton("Load History");

        JPanel inputPanel = new JPanel(new BorderLayout(5, 5));
        inputPanel.add(messageField, BorderLayout.CENTER);
        inputPanel.add(sendButton, BorderLayout.EAST);

        JPanel buttonPanel = new JPanel();
        buttonPanel.add(loadButton);
        buttonPanel.add(clearButton);

        add(scrollPane, BorderLayout.CENTER);
        add(inputPanel, BorderLayout.SOUTH);
        add(buttonPanel, BorderLayout.NORTH);

        sendButton.addActionListener(e -> sendMessage());

        messageField.addActionListener(e -> sendMessage());

        clearButton.addActionListener(e -> clearChat());

        loadButton.addActionListener(e -> loadMessages());

        loadMessages();

        setVisible(true);
    }

    void sendMessage() {
        String message = messageField.getText().trim();

        if (message.isEmpty()) {
            JOptionPane.showMessageDialog(this,
                "Please enter a message.");
            return;
        }

        String formattedMessage = "You: " + message;

        chatArea.append(formattedMessage + "\n");

        try (FileWriter writer =
            new FileWriter("chat.txt", true)) {

            writer.write(formattedMessage + "\n");

        } catch (IOException ex) {
            JOptionPane.showMessageDialog(this,
                "Error saving message.");
        }

        messageField.setText("");
    }

    void loadMessages() {
        chatArea.setText("");

        try (BufferedReader reader =
            new BufferedReader(new FileReader("chat.txt"))) {

            String line;

            while ((line = reader.readLine()) != null) {
                chatArea.append(line + "\n");
            }

        } catch (IOException ex) {
            chatArea.setText("Welcome to Chat Application!\n");
        }
    }

    void clearChat() {
        int choice = JOptionPane.showConfirmDialog(
            this,
            "Are you sure you want to clear the chat?",
            "Clear Chat",
            JOptionPane.YES_NO_OPTION
        );

        if (choice == JOptionPane.YES_OPTION) {
            chatArea.setText("");

            try (FileWriter writer =
                new FileWriter("chat.txt")) {

                writer.write("");

            } catch (IOException ex) {
                JOptionPane.showMessageDialog(this,
                    "Error clearing chat.");
            }
        }
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(() ->
            new ChatApplication()
        );
    }
}
