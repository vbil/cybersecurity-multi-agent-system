# 🎨 Soft Professional Theme Customization

## Overview

The Hugging Face Space has been customized with a soft, professional dark theme that's easy on the eyes with minimal highlighting and subtle accents.

---

## Theme Colors

### Primary Colors

- **Soft Blue-Gray**: `#6B8E9F` - Subtle accent color
  - Used for: Buttons, active tabs, borders
  - Muted and professional, not overwhelming

- **Soft Dark Background**: `#1A1D29` - Main background
  - Comfortable dark color that's easy on the eyes
  - Professional without being harsh

- **Card Background**: `#252836` - Secondary background
  - Used for: Cards, containers, input fields
  - Subtle contrast for visual hierarchy

- **Soft Light Text**: `#E8EAED` - Primary text color
  - Comfortable reading color on dark backgrounds

### Alert Colors (Soft)

- **Critical**: `#C84E5C` (Muted Red) - Immediate attention required
- **High**: `#D4A574` (Muted Orange) - High priority threats
- **Medium**: `#D4B86A` (Muted Yellow) - Medium priority warnings
- **Low**: `#81A684` (Muted Green) - Low priority, informational

---

## Design Features

### 1. Soft Header

The main header uses simple, clean styling:
- No glow effects or gradients
- Subtle and professional
- Easy to read without distraction

### 2. Soft Dark Theme

- **Background**: Soft dark (`#1A1D29`)
- **Cards**: Subtle contrast (`#252836`)
- **Benefits**:
  - Comfortable for extended use
  - Reduces eye strain
  - Professional and clean appearance

### 3. Minimal Effects

- No heavy gradients
- Subtle borders instead of bright highlights
- Clean and minimal design

### 4. Gentle Hover Effects

- Simple color transitions
- No dramatic movements
- Subtle feedback only

### 5. Custom Scrollbar

- Styled scrollbar matching the theme
- Soft blue-gray color
- Minimal and unobtrusive

---

## Configuration Files

### `.streamlit/config.toml`

This file configures Streamlit's built-in theme:

```toml
[theme]
primaryColor = "#00D4AA"
backgroundColor = "#0E1117"
secondaryBackgroundColor = "#1E2139"
textColor = "#FAFAFA"
font = "sans serif"
```

### `app.py` CSS

Custom CSS in `app.py` provides:
- Header styling with gradient text
- Alert boxes with gradients
- Button hover effects
- Tab styling
- Input field styling
- Custom scrollbar

---

## Customization Options

### Change Primary Color

To change the soft blue-gray to another color:

1. **In `.streamlit/config.toml`:**
   ```toml
   primaryColor = "#YOUR_COLOR"
   ```

2. **In `app.py` CSS:**
   - Replace all instances of `#6B8E9F` with your color
   - Replace `#7A9FB0` (lighter variant) with lighter version

### Change Background Color

1. **In `.streamlit/config.toml`:**
   ```toml
   backgroundColor = "#YOUR_BACKGROUND"
   secondaryBackgroundColor = "#YOUR_CARD_BACKGROUND"
   ```

2. **In `app.py` CSS:**
   - Update background colors in CSS rules

### Change Alert Colors

In `app.py` CSS, modify the alert classes:
- `.alert-critical` - Critical alerts
- `.alert-high` - High priority
- `.alert-medium` - Medium priority
- `.alert-low` - Low priority

---

## Color Psychology

### Why These Colors?

1. **Soft Dark Background**:
   - Comfortable for extended viewing
   - Reduces eye strain
   - Professional without being harsh

2. **Soft Blue-Gray Accent**:
   - Calm and professional
   - Not distracting or overwhelming
   - Subtle visual interest

3. **Muted Red for Critical**:
   - Still indicates urgency
   - Softer than bright red
   - Professional appearance

4. **Muted Orange for High**:
   - Warning without being alarming
   - Less aggressive than bright orange
   - Still draws attention

5. **Muted Yellow for Medium**:
   - Caution without harshness
   - Moderate priority
   - Easy on the eyes

6. **Muted Green for Low**:
   - Positive indicator
   - Calming color
   - Low priority, informational

---

## Browser Compatibility

The theme works on:
- ✅ Chrome/Edge (Chromium)
- ✅ Firefox
- ✅ Safari
- ✅ Mobile browsers

---

## Testing the Theme

### Local Testing

```bash
streamlit run app.py
```

### Docker Testing

```bash
docker build -t cybersecurity-app .
docker run -p 7860:7860 cybersecurity-app
```

### What to Check

1. ✅ Dark background displays correctly
2. ✅ Cyber green accents are visible
3. ✅ Text is readable (good contrast)
4. ✅ Buttons have hover effects
5. ✅ Alerts display with correct colors
6. ✅ Tabs are styled correctly
7. ✅ Input fields are visible

---

## Theme Files

### Required Files

- ✅ `.streamlit/config.toml` - Streamlit theme config
- ✅ `app.py` - Contains custom CSS (lines 30-200)

### File Locations

```
cybersecurity-multi-agent-system/
├── .streamlit/
│   └── config.toml          # Theme configuration
└── app.py                    # Custom CSS styling
```

---

## Deployment

### For Hugging Face Spaces

1. ✅ Upload `.streamlit/config.toml`
2. ✅ Upload `app.py` (with CSS)
3. ✅ Theme applies automatically

### File Structure

```
your-space/
├── .streamlit/
│   └── config.toml
├── app.py
├── Dockerfile
└── requirements.txt
```

---

## Summary

**Theme Features:**
- ✅ Soft professional dark theme
- ✅ Subtle blue-gray accents
- ✅ Minimal highlighting
- ✅ Easy on the eyes
- ✅ Clean and minimal design
- ✅ Comfortable for extended use

**Perfect for:**
- Long monitoring sessions
- Professional dashboards
- Extended work periods
- Users who prefer subtle themes

**Ready to deploy!** 🚀
