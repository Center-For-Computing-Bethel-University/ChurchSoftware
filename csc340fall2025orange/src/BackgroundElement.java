import javax.swing.*;

public class BackgroundElement extends JLabel {
    public BackgroundElement(int radius, int thickness) {
        setOpaque(false);
        setBorder(new BackgroundDrawer(radius, thickness));
    }
}

