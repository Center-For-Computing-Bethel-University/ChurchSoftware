import javax.swing.border.AbstractBorder;
import java.awt.*;
import java.awt.geom.RoundRectangle2D;

class BackgroundDrawer extends AbstractBorder {
    private int radius;
    private int thickness;

    public BackgroundDrawer(int radius, int thickness) {
        this.radius = radius;
        this.thickness = thickness;
    }

    @Override
    public void paintBorder(Component c, Graphics g, int x, int y, int width, int height) {
        Graphics2D g2 = (Graphics2D) g.create();
        g2.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);

        g2.setStroke(new BasicStroke(thickness));
        // Draw the rounded rectangle
        g2.setColor(c.getBackground());
        g2.fill(new RoundRectangle2D.Double(thickness, thickness,
                width - 1 - thickness, height - 1 - thickness, radius, radius));
        // Draw the rectangle border
        g2.setColor(Color.BLACK); // Or a specific border color
        g2.draw(new RoundRectangle2D.Double(x + thickness, y + thickness,
                width - 1 - thickness, height - 1 - thickness, radius, radius));
        g2.dispose();
    }

    @Override
    public Insets getBorderInsets(Component c) {
        return new Insets(radius, radius, radius, radius); // Adjust insets for padding
    }

    @Override
    public Insets getBorderInsets(Component c, Insets insets) {
        insets.left = insets.top = insets.right = insets.bottom = radius;
        return insets;
    }
}