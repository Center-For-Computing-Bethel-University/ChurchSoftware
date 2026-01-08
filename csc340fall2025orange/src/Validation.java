// Author: Aaron Douglass
// Date Authored: 10/23/25
// Last Modified By: Aaron Douglass
// Date Last Modified: 10/23/25
// Class: Validation:
// Purpose: Form field validation for text fields in GUI

import javax.swing.*;
import java.awt.*;
import java.util.List;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Map;

public class Validation {
    private final HashMap<JLabel, FormField> formElements;

    public Validation(HashMap<JLabel, FormField> formElements) {
        this.formElements = formElements;
    }

    public ArrayList<String> getInvalidFields() {
        ArrayList<String> invalidFields = new ArrayList<>();

        for (Map.Entry<JLabel, FormField> entry : formElements.entrySet()) {
            JLabel label = entry.getKey();
            FormField field = entry.getValue();

            if (!field.isValid()) {
                label.setForeground(Color.RED);
                field.setBorder(BorderFactory.createLineBorder(Color.RED, 2));
                invalidFields.add(field.getName());
            } else {
                label.setForeground(Color.BLACK);
                field.setBorder(BorderFactory.createLineBorder(Color.BLACK, 2));
            }
        }

        return invalidFields;
    }
}
