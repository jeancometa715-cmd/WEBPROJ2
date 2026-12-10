
import javax.swing.*;
import javax.sound.sampled.*;
import java.awt.*;
import java.io.*;

public class MusicPlayer extends JFrame {

    JLabel songLabel;
    Clip clip;

    public MusicPlayer() {
        setTitle("Java Music Player");
        setSize(450, 300);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null);

        songLabel = new JLabel("No music selected", JLabel.CENTER);
        songLabel.setFont(new Font("Arial", Font.BOLD, 16));

        JButton openButton = new JButton("Open Music");
        JButton playButton = new JButton("Play");
        JButton pauseButton = new JButton("Pause");
        JButton stopButton = new JButton("Stop");

        JPanel buttonPanel = new JPanel();

        buttonPanel.add(openButton);
        buttonPanel.add(playButton);
        buttonPanel.add(pauseButton);
        buttonPanel.add(stopButton);

        add(songLabel, BorderLayout.CENTER);
        add(buttonPanel, BorderLayout.SOUTH);

        openButton.addActionListener(e -> openMusic());
        playButton.addActionListener(e -> playMusic());
        pauseButton.addActionListener(e -> pauseMusic());
        stopButton.addActionListener(e -> stopMusic());

        setVisible(true);
    }

    void openMusic() {
        JFileChooser chooser = new JFileChooser();

        chooser.setFileFilter(
            new javax.swing.filechooser.FileNameExtensionFilter(
                "WAV Audio Files", "wav"
            )
        );

        int result = chooser.showOpenDialog(this);

        if (result == JFileChooser.APPROVE_OPTION) {
            try {
                if (clip != null && clip.isOpen()) {
                    clip.close();
                }

                File file = chooser.getSelectedFile();

                AudioInputStream audio =
                    AudioSystem.getAudioInputStream(file);

                clip = AudioSystem.getClip();
                clip.open(audio);

                songLabel.setText(file.getName());

            } catch (Exception ex) {
                JOptionPane.showMessageDialog(this,
                    "Unable to open audio file: " + ex.getMessage());
            }
        }
    }

    void playMusic() {
        if (clip == null) {
            JOptionPane.showMessageDialog(this,
                "Please select a music file first.");
            return;
        }

        if (!clip.isRunning()) {
            if (clip.getMicrosecondPosition() >=
                clip.getMicrosecondLength()) {
                clip.setMicrosecondPosition(0);
            }

            clip.start();
        }
    }

    void pauseMusic() {
        if (clip != null && clip.isRunning()) {
            clip.stop();
        }
    }

    void stopMusic() {
        if (clip != null) {
            clip.stop();
            clip.setMicrosecondPosition(0);
        }
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(() ->
            new MusicPlayer()
        );
    }
}
