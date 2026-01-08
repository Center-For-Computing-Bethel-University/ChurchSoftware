import java.awt.*;
import java.awt.geom.RoundRectangle2D;
import javax.swing.*;

class RoundedButton extends JButton {
    private int radius;

    RoundedButton(String text, int radius) {
        super(text);
        setOpaque(false);
        setContentAreaFilled(false);
        this.radius = radius;
    }

    RoundedButton(String text) {
        super(text);
        setOpaque(false);
        setContentAreaFilled(false);
        this.radius = 15;
    }

    @Override
    protected void paintComponent(Graphics g) {
        Graphics2D g2 = (Graphics2D) g.create();
        g2.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);

        g2.setColor(getBackground()); // Use the label's background color
        g2.fill(new RoundRectangle2D.Double(0, 0, getWidth() - 1, getHeight() - 1, radius, radius));

        super.paintComponent(g); // Paint the label's text and icon
        g2.dispose();
    }
}