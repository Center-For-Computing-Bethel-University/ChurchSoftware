import javax.swing.*;
import java.awt.*;
import java.awt.event.*;

public class FormField extends JTextField {
    private String name;
    private String defaultText;
    private boolean nullable;

    public FormField(String defaultText, String name, boolean nullable, int x, int y, int width) {
        super(defaultText);
        this.name = name;
        this.defaultText = defaultText;
        this.nullable = nullable;

        this.setFont(new Font("Arial", Font.PLAIN, 15));
        this.setForeground(Color.GRAY);
        this.setSize(width, 35);
        this.setLocation(x, y);
        this.setBorder(BorderFactory.createLineBorder(Color.BLACK, 2));
        addFocusListener(this);
    }

    private void addFocusListener(JTextField input) {
        input.addFocusListener(new FocusListener() {
            String defaultText;

            @Override
            public void focusGained(FocusEvent e) {
                if (input.getForeground().equals(Color.GRAY)) {
                    defaultText = input.getText();
                    input.setText(null);
                    input.setForeground(Color.BLACK);
                }
            }

            @Override
            public void focusLost(FocusEvent e) {
                if (input.getText().isEmpty()) {
                    input.setText(defaultText);
                    input.setForeground(Color.GRAY);
                }
            }
        });
    }

    public String getName() {return name;}
    public String getDefaultText() {return defaultText;}
    public boolean isNullable() {return nullable;}

    // Data validation for the form field
    @Override
    public boolean isValid() {
        // Avoid crashing during early construction
        if (getDocument() == null) {return true;}
        String text = getText();

        if (text == null) {text = "";}
        text = text.trim();

        // If the field is nullable, it's always valid
        if (nullable) {return true;}

        // If empty or still showing placeholder, it's invalid
        if (this.isEnabled() && (text.isEmpty() || text.equals(defaultText.trim()))) {return false;}

        // Format-specific validation
        if ("Amount".equalsIgnoreCase(name)) {
            try {
                double value = Double.parseDouble(text);
                return value >= 0;
            } catch (NumberFormatException e) {
                return false;
            }
        }

        return true;
    }

}