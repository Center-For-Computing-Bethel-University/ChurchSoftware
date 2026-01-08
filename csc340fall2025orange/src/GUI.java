import javax.swing.*;
import javax.swing.plaf.metal.MetalCheckBoxIcon;
import java.awt.*;
import java.awt.event.*;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;

public class GUI {
    private JFrame frame;
    private RoundedButton[] optionButtons;
    private final RoundedButton submitButton;
    private final RoundedButton backButton;
    private final int buttonWidth = 200;
    private int buttonHeight = 60;
    private final int titleHeight = 80;
    private int numButtons = 0;
    private BackgroundElement titleBackground;
    private BackgroundElement formBackground;
    private final String mainTitle = "Church Donations Management App";
    private JLabel titleElement;
    private final String backText = "← Back";
    private final String donationText = "Add Donation";
    private final String fileText = "Enter Donations From File";
    private final ArrayList<String> pageStack = new ArrayList<>(0);
    private final Color backgroundColor = new Color(74, 74, 74);
    private final Color hoverColor = new Color(144, 144, 144);
    private final Color clickColor = Color.LIGHT_GRAY;
    private final HashMap<JLabel, FormField> formElements = new HashMap<>(0);
    private final ArrayList<JLabel> warningLabels = new ArrayList<>(0);
    private JLabel moneyLabel;
    private JLabel cashLabel;
    private JCheckBox cashCheckBox;
    private final double FOV = 1.5;
    private final JLabel formWarningLabel = new JLabel("");

    public GUI() {
        setupFrame();
        setupOptionButtons(frame.getContentPane());
        setupTitle();

        backButton = setupButton(new RoundedButton(backText));
        submitButton = setupSubmitButton(new RoundedButton("Submit"));

        setupFormBackground();
        updateBackButtonLocation();

        frame.add(titleElement);
        frame.add(titleBackground);
        frame.add(backButton);
        addResizeListener();

        frame.setVisible(true);
    }

    private void resetFormBackground() {
        if (formBackground != null) {
            frame.remove(formBackground);
            formBackground = null;
        }
    }

    private void setupFormBackground() {
        formBackground = new BackgroundElement(15, 3);

        setupCenterLabel(formBackground);
        formBackground.setBackground(Color.WHITE);
    }

    private void addResizeListener() {
        frame.addComponentListener(new ComponentAdapter() {
            @Override
            public void componentResized(ComponentEvent e) {
                updateElementLocations();
            }
        });
    }

    private void updateElementLocations() {
        int titleWidth = 500;
        if (titleElement.getText().equals(mainTitle)) {
            updateButtonLocations(optionButtons);
        } else {
            resetFormBackground();
            setupFormBackground();
            updateLabelLocation(formBackground, 5, titleHeight + 10, frame.getWidth() - 25,
                    frame.getHeight() - titleHeight - 55);
            frame.add(formBackground);
            updateSubmitButtonLocation(submitButton);
        }
        updateLabelLocation(titleBackground, frame.getWidth() / 2 - (titleWidth / 2), 5,
                titleWidth, titleHeight);
        updateLabelLocation(titleElement, frame.getWidth() / 2 - (titleWidth / 2), 5,
                titleWidth, titleHeight);
        backButton.setEnabled(!(pageStack.isEmpty()));
    }

    private void setupTitle() {
        titleBackground = new BackgroundElement(15, 3);
        titleElement = new JLabel(mainTitle);
        setupCenterLabel(titleBackground);
        setupCenterLabel(titleElement);
    }

    private void setupFrame() {
        double height = Toolkit.getDefaultToolkit().getScreenSize().getHeight();
        double width = Toolkit.getDefaultToolkit().getScreenSize().getWidth();
        double sizeFactor = 2.5 / 3;

        frame = new JFrame(mainTitle);
        frame.setBounds(100, 100, 450, 300);
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setLayout(null);
        frame.setSize((int) (sizeFactor * width), (int) (sizeFactor * height));
        frame.setMinimumSize(frame.getSize());
        frame.setLocationRelativeTo(null);
        frame.getContentPane().setBackground(new Color(74, 74, 74));
    }

    private void setupOptionButtons(Container panel) {
        String budgetText = "Budget";
        int maxButtons = 6;

        optionButtons = new RoundedButton[maxButtons];
        optionButtons[0] = setupButton(new RoundedButton(donationText));
        optionButtons[1] = setupButton(new RoundedButton(fileText));
        optionButtons[2] = setupButton(new RoundedButton(budgetText));
        updateButtonLocations(optionButtons);
        for (RoundedButton b : optionButtons) {
            if (b != null) {
                panel.add(b);
            }
        }
        optionButtons[2].setEnabled(false);

        if (numButtons > 2) {
            buttonHeight = (int) (buttonHeight * Math.pow(0.95, numButtons));
        }
    }

    public void updateButtonLocations(JButton[] buttons) {
        int temp = 0;
        for (JButton b : buttons) {
            if (b != null) {
                b.setBounds(
                        frame.getWidth() / 2 - (buttonWidth),
                        titleHeight + 50 + ((buttonHeight + 3) * temp),
                        buttonWidth * 2, buttonHeight);
                temp++;
            }
        }
    }

    public void updateBackButtonLocation() {
        backButton.setBounds(5, 5, buttonWidth, buttonHeight);
    }

    public void updateLabelLocation(JLabel label, int x, int y, int width, int height) {
        label.setBounds(x, y, width, height);
    }

    private void updateSubmitButtonLocation(JButton button) {
        int submitButtonHeight = 60;
        button.setBounds((frame.getWidth() - buttonWidth) / 2 ,
                frame.getHeight() - (int) (submitButtonHeight * 1.8),
                buttonWidth, (int) (submitButtonHeight * 0.8));
    }

    public void setupCenterLabel(JLabel label) {
        label.setHorizontalAlignment(SwingConstants.CENTER);
        label.setVerticalAlignment(SwingConstants.CENTER);
        label.setFont(new Font("Serif", Font.BOLD, 30));
        label.setForeground(Color.BLACK);
    }

    protected void buttonClicked(String text) {
        if (text.equals("Submit")) {
            if (titleElement.getText().equals(fileText)) {
                submitFromFile();
            } else {
                submitForm();
            }
        } else if (!text.equals(backText)) {
            goTo(text, false);
        } else if (!titleElement.getText().equals(mainTitle)) {
            goTo(pageStack.getLast(), true);
        }
        updateElementLocations();
    }

    private void setupFormElements() {
        int offset = (frame.getWidth() - (int) (450 * FOV)) / 2;
        setupFormElement(" 20", "Day", offset, 150, (int) (145 * FOV), false);
        setupFormElement(" January", "Month", (int) (150 * FOV) + offset, 150, (int) (145 * FOV), false);
        setupFormElement(" 2025", "Year", (int) (300 * FOV) + offset, 150, (int) (145 * FOV), false);

        setupFormElement(" John", "First Name", offset, 220, (int) (220 * FOV), false);
        setupFormElement(" Smith", "Last Name", (int) (225 * FOV) + offset, 220, (int) (220 * FOV), false);

        setupFormElement(" Youth", "Department 1", offset, 290, (int) (145 * FOV), false);
        setupFormElement(" Missions", "Department 2", (int) (150 * FOV) + offset, 290, (int) (145 * FOV), true);
        setupFormElement(" Small Groups", "Department 3", (int) (300 * FOV) + offset, 290, (int) (145 * FOV), true);

        setupFormElement(" 125.35", "Amount", offset, 360, (int) (445 * FOV), false);
        moneyLabel = setupLabel("$ ", offset - 15, 385, 20);

        setupFormElement(" 123456", "Donator ID", offset, 430, (int) (445 * FOV), true);
        setupCashCheckBox(offset);

        setupFormElement(" 1234", "Check Num", offset, 530, (int) (445 * FOV), false);

    }

    // Get the location of the given string (name of the form element) in the hash table
    private int getHashLocation (String element) {
        int index = 0;
        for (FormField f : formElements.values()) {
            if (f.getName().equalsIgnoreCase(element)) {
                return index;
            }
            index++;
        }
        return -1; // not found
    }

    // Runs on submit button click when in Enter Donation From File Page
    private void submitFromFile() {
        FormField fileField = findFormField("Filename");
        ArrayList<String> updateText = new ArrayList<>();

        if (fileField != null && readFromFile(fileField.getText(), updateText)) {
            ConnectDatabase.post(Integer.parseInt(updateText.get(1)), updateText.get(0),
                    Integer.parseInt(updateText.get(3)), updateText.get(4), updateText.get(2), Integer.parseInt(updateText.get(10)));

            System.out.println("Form Submission Successful");
        }
    }

    // Runs on submit button click when in Enter Donation Page
    private void submitForm() {
        // Form Validation
        ArrayList<String> updateText = new ArrayList<>();
        Validation validator = new Validation(formElements);
        List<String> invalidFields = validator.getInvalidFields();

        if (!invalidFields.isEmpty()) {
            formWarningLabel.setText("Please correct the following fields: ");
            return;
        }

        formWarningLabel.setText("");
        if (cashCheckBox != null) {cashCheckBox.setSelected(false);}

        for (FormField f : formElements.values()) {
            if (f != null) {
                System.out.println(f.getName());

                updateText.add(f.getText());
                f.setText(f.getDefaultText());
                f.setForeground(Color.GRAY);
            }
        }
        ConnectDatabase.post(Integer.parseInt(updateText.get(getHashLocation("Day"))),
                             updateText.get(getHashLocation("Month")),
                             Integer.parseInt(updateText.get(getHashLocation("Year"))),
                             updateText.get(getHashLocation("First Name")),
                             updateText.get(getHashLocation("Last Name")),
                             Integer.parseInt(updateText.get(getHashLocation("Amount"))));

        System.out.println("Form Submission Successful");
    }

    private boolean readFromFile(String filename, ArrayList<String> updateText) {
        // Add file reading logic that goes through both input and file format validation
        // If successful, send data to database
        // Add elements to updateText with the following order
        // (regardless of what order the information is read from file in,
            // the elements need to be added in this order):
        /*
            updateText.add([insert_item_here]);
            0. Month
            1. Day
            2. Last Name
            3. Year
            4. First Name
            5. Department 1
            6. Donator ID
            7. Department 3
            8. Check Num
            9. Department 2
            10. Amount
        */

        ConnectDatabase.post(Integer.parseInt(updateText.get(1)), updateText.get(0),
                Integer.parseInt(updateText.get(3)), updateText.get(4), updateText.get(2), Integer.parseInt(updateText.get(10)));
        return true;
    }

    private void setupCashCheckBox(int offset) {
        cashLabel = setupLabel("Cash", offset, 500, (int) (60 * FOV));
        cashCheckBox = new JCheckBox();
        cashCheckBox.setBounds(60 + offset, 500 - (int) (10 * (FOV - 1)), (int) (30 * FOV), (int) (20 * FOV));
        cashCheckBox.setIcon(new MetalCheckBoxIcon() {
            @Override
            protected int getControlSize() {
                return 20; // Set the desired size
            }

            @Override
            protected void drawCheck(Component c, Graphics g, int x, int y) {
                int controlSize = getControlSize();
                g.setColor(new Color(8, 163, 0));
                g.fillRect( x+3, y+4, 4, controlSize-7 );
                g.drawLine( x+(controlSize-4), y+3, x+5, y+(controlSize-6) );
                g.drawLine( x+(controlSize-4), y+4, x+5, y+(controlSize-5) );
                g.drawLine( x+(controlSize-4), y+5, x+5, y+(controlSize-4) );
                g.drawLine( x+(controlSize-4), y+6, x+5, y+(controlSize-3) );
            }
        });
        cashCheckBox.setBackground(Color.WHITE);
        cashCheckBox.addItemListener(e -> {
            FormField curr = findFormField("Routing Num");
            if (curr != null) {curr.setEnabled(!curr.isEnabled());}
            curr = findFormField("Check Num");
            if (curr != null) {curr.setEnabled(!curr.isEnabled());}
            curr = findFormField("Account Num");
            if (curr != null) {curr.setEnabled(!curr.isEnabled());}
        });
    }

    private FormField findFormField(String text) {
        for (FormField f : formElements.values()) {
            if (f.getName().equals(text)) {
                return f;
            }
        }
        return null;
    }

    private void goTo(String text, boolean removeLog) {
        if (removeLog) {
            pageStack.removeLast();
        } else {
            pageStack.add(titleElement.getText());
        }
        resetPage();
        titleElement.setText(text);

        addElements(text);
        frame.repaint();
    }

    private void addElements(String text) {
        int width;
        switch (text) {
            case mainTitle:
                for (RoundedButton b : optionButtons) {
                    if (b != null) {
                        b.setBackground(backgroundColor);
                        frame.add(b);
                    }
                }
                backButton.setBackground(null);
                clearFormElements();
                break;
            case donationText:
                setupFormElements();
                addDonationComponents();
                break;
            case fileText:
                width = 450;
                setupFormElement("input.txt", "Filename", (frame.getWidth() - width) / 2, (frame.getHeight() - 20) / 2, width, false);
                centerFormElements();

                frame.add(submitButton);
                resetFormBackground();
                setupFormBackground();
                frame.add(formBackground);
        }
    }

    private void centerFormElements() {
        for (JLabel label : formElements.keySet()) {
            if (label != null) {
                label.setHorizontalAlignment(JLabel.CENTER);
                frame.add(label);
            }
        }
        for (FormField f : formElements.values()) {
            if (f != null) {
                f.setHorizontalAlignment(JLabel.CENTER);
                frame.add(f);
            }
        }
    }

    private void addDonationComponents() {
        for (JLabel label : formElements.keySet()) {if (label != null) {frame.add(label);}}
        for (FormField f : formElements.values()) {if (f != null) {frame.add(f);}}

        frame.add(moneyLabel);
        frame.add(cashLabel);
        frame.add(cashCheckBox);
        frame.add(submitButton);
        resetFormBackground();
        setupFormBackground();
        frame.add(formBackground);
        formWarningLabel.setForeground(Color.RED);
        formWarningLabel.setFont(new Font("Arial", Font.BOLD, 14));
        formWarningLabel.setBounds(100, 360, 400, 40); // Adjust position as needed
        formWarningLabel.setText(""); // Clear any previous warnings
        frame.add(formWarningLabel);
    }

    private void clearFormElements() {formElements.clear();}

    private void setupFormElement(String text, String name, int x, int y, int width, boolean nullable) {
        JLabel label = setupLabel(name, x, y, width);
        FormField formField = new FormField(text, name, nullable, x, y + 20, width);
        formElements.put(label, formField);
    }

    private JLabel setupLabel(String name, int x, int y, int width) {
        JLabel label = new JLabel(name);
        label.setFont(new Font("Arial", Font.BOLD, 20));
        label.setForeground(Color.BLACK);
        label.setSize(width, 20);
        label.setLocation(x, y);
        return label;
    }

    private void resetPage() {
        frame.getContentPane().removeAll();
        frame.add(titleElement);
        frame.add(titleBackground);
        frame.add(backButton);
    }

    private RoundedButton setupSubmitButton(RoundedButton button) {
        if (formBackground == null) {
            setupFormBackground();
        }
        button.setBackground(formBackground.getBackground());
        button.setForeground(Color.BLACK);
        button.setFont(new Font("Arial", Font.BOLD, 20));
        button.setOpaque(true);
        button.addMouseListener(new MouseListener() {
            @Override
            public void mouseClicked(MouseEvent e) {}
            @Override
            public void mousePressed(MouseEvent e) {
                if (button.isEnabled()) {
                    button.setBackground(hoverColor.darker());
                }
            }
            @Override
            public void mouseReleased(MouseEvent e) {
                if (button.isEnabled()) {
                    button.setBackground(hoverColor);
                    buttonClicked(button.getText());
                }
            }
            @Override
            public void mouseEntered(MouseEvent e) {
                if (button.isEnabled()) {
                    button.setBackground(hoverColor);
                }
            }
            @Override
            public void mouseExited(MouseEvent e) {
                if (button.isEnabled()) {
                    button.setBackground(formBackground.getBackground());
                }
            }
        });
        button.setFocusPainted(false); // Optional: removes focus border
        button.setBorder(new RoundedButtonBorder(15, Color.black, 3));
        return button;
    }

    private RoundedButton setupButton(RoundedButton b) {
        b.setBackground(null);
        b.setForeground(Color.WHITE);
        b.setFont(new Font("Arial", Font.BOLD, 20));
        b.setOpaque(true);
        b.addMouseListener(new MouseListener() {
            @Override
            public void mouseClicked(MouseEvent e) {}
            @Override
            public void mousePressed(MouseEvent e) {
                if (b.isEnabled()) {
                    b.setBackground(clickColor);
                }
            }
            @Override
            public void mouseReleased(MouseEvent e) {
                if (b.isEnabled()) {
                    b.setBackground(hoverColor);
                    buttonClicked(b.getText());
                }
            }
            @Override
            public void mouseEntered(MouseEvent e) {
                if (b.isEnabled()) {
                    b.setBackground(hoverColor);
                }
            }
            @Override
            public void mouseExited(MouseEvent e) {
                if (b.isEnabled()) {
                    b.setBackground(backgroundColor);
                }
            }
        });
        b.setFocusPainted(false); // Optional: removes focus border
        b.setBorder(new RoundedButtonBorder(15, Color.black, 3));
        numButtons++;
        return b;
    }
}
