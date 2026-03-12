import tkinter as tk
from tkinter import ttk, messagebox
import re
import math
import string

class PasswordCheckerGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("🔐 Password Strength Checker")
        self.window.geometry("700x800")
        self.window.resizable(False, False)
        
        # Color scheme
        self.colors = {
            'bg': '#2C3E50',
            'fg': '#ECF0F1',
            'accent': '#3498DB',
            'success': '#27AE60',
            'warning': '#F39C12',
            'error': '#E74C3C',
            'info': '#3498DB',
            'card': '#34495E',
            'very_weak': '#E74C3C',
            'weak': '#F39C12',
            'medium': '#F1C40F',
            'strong': '#2ECC71',
            'very_strong': '#27AE60'
        }
        
        self.window.configure(bg=self.colors['bg'])
        self.setup_ui()
        
    def setup_ui(self):
        """Create the user interface"""
        
        # Title Frame
        title_frame = tk.Frame(self.window, bg=self.colors['bg'])
        title_frame.pack(fill='x', padx=20, pady=(20, 10))
        
        title_label = tk.Label(
            title_frame,
            text="🔐 PASSWORD CAPABILITY CHECKER",
            font=('Arial', 24, 'bold'),
            bg=self.colors['bg'],
            fg=self.colors['accent']
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="Check your password strength and get improvement tips",
            font=('Arial', 12),
            bg=self.colors['bg'],
            fg=self.colors['fg']
        )
        subtitle_label.pack()
        
        # Main Content Frame
        main_frame = tk.Frame(self.window, bg=self.colors['bg'])
        main_frame.pack(fill='both', expand=True, padx=30, pady=20)
        
        # Password Input Section
        input_frame = tk.Frame(main_frame, bg=self.colors['card'], relief='raised', bd=2)
        input_frame.pack(fill='x', pady=(0, 20))
        
        input_label = tk.Label(
            input_frame,
            text="Enter Password to Check:",
            font=('Arial', 14, 'bold'),
            bg=self.colors['card'],
            fg=self.colors['fg']
        )
        input_label.pack(pady=(15, 5))
        
        # Password entry with show/hide toggle
        entry_frame = tk.Frame(input_frame, bg=self.colors['card'])
        entry_frame.pack(pady=10)
        
        self.password_var = tk.StringVar()
        self.password_var.trace('w', self.on_password_change)
        
        self.password_entry = tk.Entry(
            entry_frame,
            textvariable=self.password_var,
            font=('Arial', 14),
            width=30,
            show='•',
            bg='white',
            fg='black'
        )
        self.password_entry.pack(side='left', padx=(0, 10))
        
        self.show_password_var = tk.BooleanVar()
        self.show_password_check = tk.Checkbutton(
            entry_frame,
            text="Show",
            variable=self.show_password_var,
            command=self.toggle_password_visibility,
            bg=self.colors['card'],
            fg=self.colors['fg'],
            selectcolor=self.colors['card']
        )
        self.show_password_check.pack(side='left')
        
        # Generate password button
        generate_btn = tk.Button(
            input_frame,
            text="🎲 Generate Strong Password",
            font=('Arial', 11),
            bg=self.colors['info'],
            fg='white',
            command=self.generate_password
        )
        generate_btn.pack(pady=(0, 15))
        
        # Strength Meter Section
        meter_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        meter_frame.pack(fill='x', pady=10)
        
        self.strength_label = tk.Label(
            meter_frame,
            text="Password Strength: Not Checked",
            font=('Arial', 14, 'bold'),
            bg=self.colors['bg'],
            fg=self.colors['fg']
        )
        self.strength_label.pack()
        
        # Progress bar for strength
        self.strength_bar = ttk.Progressbar(
            meter_frame,
            length=400,
            mode='determinate',
            style='Strength.Horizontal.TProgressbar'
        )
        self.strength_bar.pack(pady=10)
        
        # Score display
        self.score_label = tk.Label(
            meter_frame,
            text="Score: 0/100",
            font=('Arial', 12),
            bg=self.colors['bg'],
            fg=self.colors['fg']
        )
        self.score_label.pack()
        
        # Criteria Check Section
        criteria_frame = tk.Frame(main_frame, bg=self.colors['card'], relief='raised', bd=2)
        criteria_frame.pack(fill='x', pady=20)
        
        criteria_title = tk.Label(
            criteria_frame,
            text="📋 Password Criteria Check",
            font=('Arial', 14, 'bold'),
            bg=self.colors['card'],
            fg=self.colors['fg']
        )
        criteria_title.pack(pady=(15, 10))
        
        self.criteria_labels = {}
        criteria = [
            ("length", "✓ Length (minimum 8 characters)"),
            ("uppercase", "✓ Uppercase letter (A-Z)"),
            ("lowercase", "✓ Lowercase letter (a-z)"),
            ("numbers", "✓ Number (0-9)"),
            ("special", "✓ Special character (!@#$%^&*)")
        ]
        
        for key, text in criteria:
            frame = tk.Frame(criteria_frame, bg=self.colors['card'])
            frame.pack(fill='x', padx=30, pady=2)
            
            label = tk.Label(
                frame,
                text="❌",
                font=('Arial', 12),
                bg=self.colors['card'],
                fg=self.colors['error']
            )
            label.pack(side='left', padx=(0, 10))
            
            text_label = tk.Label(
                frame,
                text=text,
                font=('Arial', 11),
                bg=self.colors['card'],
                fg=self.colors['fg'],
                anchor='w'
            )
            text_label.pack(side='left', fill='x', expand=True)
            
            self.criteria_labels[key] = label
        
        # Suggestions Section
        suggestions_frame = tk.Frame(main_frame, bg=self.colors['card'], relief='raised', bd=2)
        suggestions_frame.pack(fill='both', expand=True, pady=10)
        
        suggestions_title = tk.Label(
            suggestions_frame,
            text="💡 Improvement Suggestions",
            font=('Arial', 14, 'bold'),
            bg=self.colors['card'],
            fg=self.colors['fg']
        )
        suggestions_title.pack(pady=(15, 10))
        
        # Text widget for suggestions
        self.suggestions_text = tk.Text(
            suggestions_frame,
            font=('Arial', 11),
            height=6,
            width=50,
            wrap='word',
            bg=self.colors['bg'],
            fg=self.colors['fg'],
            relief='flat'
        )
        self.suggestions_text.pack(padx=20, pady=(0, 15))
        
        # Time to crack estimate
        crack_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        crack_frame.pack(fill='x', pady=10)
        
        self.crack_label = tk.Label(
            crack_frame,
            text="Estimated time to crack: Not available",
            font=('Arial', 11, 'italic'),
            bg=self.colors['bg'],
            fg=self.colors['info']
        )
        self.crack_label.pack()
        
        # Bottom buttons
        button_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        button_frame.pack(pady=20)
        
        check_btn = tk.Button(
            button_frame,
            text="🔍 Check Password",
            font=('Arial', 12, 'bold'),
            bg=self.colors['success'],
            fg='white',
            width=15,
            command=self.check_password
        )
        check_btn.pack(side='left', padx=5)
        
        clear_btn = tk.Button(
            button_frame,
            text="🗑️ Clear",
            font=('Arial', 12, 'bold'),
            bg=self.colors['warning'],
            fg='white',
            width=15,
            command=self.clear_all
        )
        clear_btn.pack(side='left', padx=5)
        
        # Status bar at bottom
        self.status_bar = tk.Label(
            self.window,
            text="Ready to check passwords...",
            bg=self.colors['card'],
            fg=self.colors['fg'],
            relief='sunken',
            anchor='w'
        )
        self.status_bar.pack(side='bottom', fill='x')
        
    def toggle_password_visibility(self):
        """Toggle password visibility"""
        if self.show_password_var.get():
            self.password_entry.config(show='')
        else:
            self.password_entry.config(show='•')
    
    def on_password_change(self, *args):
        """Auto-check as user types"""
        self.check_password()
    
    def check_password(self):
        """Check password strength and update UI"""
        password = self.password_var.get()
        
        if not password:
            self.reset_display()
            return
        
        # Check criteria
        checks = {
            'length': len(password) >= 8,
            'uppercase': bool(re.search(r'[A-Z]', password)),
            'lowercase': bool(re.search(r'[a-z]', password)),
            'numbers': bool(re.search(r'[0-9]', password)),
            'special': bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))
        }
        
        # Update criteria labels
        for key, label in self.criteria_labels.items():
            if checks[key]:
                label.config(text="✅", fg=self.colors['success'])
            else:
                label.config(text="❌", fg=self.colors['error'])
        
        # Calculate score
        score = self.calculate_score(password, checks)
        
        # Update strength meter
        self.update_strength_display(score)
        
        # Generate suggestions
        suggestions = self.generate_suggestions(password, checks)
        self.update_suggestions(suggestions)
        
        # Update crack time estimate
        crack_time = self.estimate_crack_time(password)
        self.crack_label.config(text=f"⏱️ Estimated time to crack: {crack_time}")
        
        # Update status bar
        self.status_bar.config(text=f"Password length: {len(password)} characters")
    
    def calculate_score(self, password, checks):
        """Calculate password strength score"""
        score = 0
        
        # Length score (up to 30 points)
        length = len(password)
        if length >= 16:
            score += 30
        elif length >= 12:
            score += 25
        elif length >= 8:
            score += 15
        else:
            score += length * 1.5
        
        # Criteria scores (10 points each)
        for key, passed in checks.items():
            if key != 'length' and passed:
                score += 10
        
        # Bonus for variety
        if checks['uppercase'] and checks['lowercase'] and checks['numbers'] and checks['special']:
            score += 10
        
        # Entropy bonus (character variety)
        char_types = 0
        if re.search(r'[a-z]', password): char_types += 1
        if re.search(r'[A-Z]', password): char_types += 1
        if re.search(r'[0-9]', password): char_types += 1
        if re.search(r'[^a-zA-Z0-9]', password): char_types += 1
        
        score += char_types * 5
        
        # Penalty for common patterns
        common_patterns = ['123', 'abc', 'password', 'qwerty', 'admin', 'letmein']
        for pattern in common_patterns:
            if pattern in password.lower():
                score -= 10
        
        # Ensure score is between 0 and 100
        return max(0, min(100, score))
    
    def update_strength_display(self, score):
        """Update strength meter and label"""
        self.strength_bar['value'] = score
        self.score_label.config(text=f"Score: {int(score)}/100")
        
        if score < 20:
            strength = "VERY WEAK"
            color = self.colors['very_weak']
        elif score < 40:
            strength = "WEAK"
            color = self.colors['weak']
        elif score < 60:
            strength = "MEDIUM"
            color = self.colors['medium']
        elif score < 80:
            strength = "STRONG"
            color = self.colors['strong']
        else:
            strength = "VERY STRONG"
            color = self.colors['very_strong']
        
        self.strength_label.config(
            text=f"Password Strength: {strength}",
            fg=color
        )
    
    def generate_suggestions(self, password, checks):
        """Generate improvement suggestions"""
        suggestions = []
        
        if not checks['length']:
            suggestions.append("• Make your password longer (minimum 8 characters, ideally 12+)")
        
        if not checks['uppercase']:
            suggestions.append("• Add at least one uppercase letter (A-Z)")
        
        if not checks['lowercase']:
            suggestions.append("• Add at least one lowercase letter (a-z)")
        
        if not checks['numbers']:
            suggestions.append("• Add at least one number (0-9)")
        
        if not checks['special']:
            suggestions.append("• Add at least one special character (!@#$%^&*)")
        
        # Check for common patterns
        common = ['123', 'abc', 'password', 'qwerty', 'admin']
        for pattern in common:
            if pattern in password.lower():
                suggestions.append(f"• Avoid common patterns like '{pattern}'")
        
        # Check for sequential characters
        if re.search(r'(?:abc|bcd|cde|def|efg|fgh|ghi|hij|ijk|jkl|klm|lmn|mno|nop|opq|pqr|qrs|rst|stu|tuv|uvw|vwx|wxy|xyz)', password.lower()):
            suggestions.append("• Avoid sequential letters (like 'abc')")
        
        if re.search(r'123|234|345|456|567|678|789', password):
            suggestions.append("• Avoid sequential numbers (like '123')")
        
        # Check for repeated characters
        if re.search(r'(.)\1{2,}', password):
            suggestions.append("• Avoid repeating the same character multiple times")
        
        if not suggestions:
            suggestions.append("✓ Excellent! Your password meets all criteria!")
            suggestions.append("  Keep it safe and don't reuse it elsewhere.")
        
        return suggestions
    
    def estimate_crack_time(self, password):
        """Estimate time to crack password"""
        if not password:
            return "Not available"
        
        # Calculate character set size
        char_set_size = 0
        if re.search(r'[a-z]', password): char_set_size += 26
        if re.search(r'[A-Z]', password): char_set_size += 26
        if re.search(r'[0-9]', password): char_set_size += 10
        if re.search(r'[^a-zA-Z0-9]', password): char_set_size += 32
        
        if char_set_size == 0:
            return "Not available"
        
        # Calculate possible combinations
        combinations = char_set_size ** len(password)
        
        # Assume 10 billion guesses per second (modern hardware)
        seconds = combinations / 10_000_000_000
        
        if seconds < 1:
            return "Instant"
        elif seconds < 60:
            return f"{seconds:.1f} seconds"
        elif seconds < 3600:
            return f"{seconds/60:.1f} minutes"
        elif seconds < 86400:
            return f"{seconds/3600:.1f} hours"
        elif seconds < 31536000:
            return f"{seconds/86400:.1f} days"
        elif seconds < 31536000 * 100:
            return f"{seconds/31536000:.1f} years"
        else:
            return "Centuries"
    
    def update_suggestions(self, suggestions):
        """Update suggestions text widget"""
        self.suggestions_text.delete(1.0, tk.END)
        for suggestion in suggestions:
            self.suggestions_text.insert(tk.END, suggestion + "\n")
    
    def generate_password(self):
        """Generate a strong random password"""
        length = 16
        chars = string.ascii_letters + string.digits + "!@#$%^&*"
        
        # Ensure at least one of each type
        password = [
            random.choice(string.ascii_lowercase),
            random.choice(string.ascii_uppercase),
            random.choice(string.digits),
            random.choice("!@#$%^&*")
        ]
        
        # Fill the rest randomly
        for _ in range(length - 4):
            password.append(random.choice(chars))
        
        # Shuffle the password
        random.shuffle(password)
        generated = ''.join(password)
        
        self.password_var.set(generated)
        self.status_bar.config(text="✨ Strong password generated!")
    
    def clear_all(self):
        """Clear all fields"""
        self.password_var.set("")
        self.show_password_var.set(False)
        self.password_entry.config(show='•')
        self.reset_display()
        self.status_bar.config(text="Ready to check passwords...")
    
    def reset_display(self):
        """Reset display to default state"""
        self.strength_bar['value'] = 0
        self.strength_label.config(text="Password Strength: Not Checked", fg=self.colors['fg'])
        self.score_label.config(text="Score: 0/100")
        self.crack_label.config(text="Estimated time to crack: Not available")
        
        # Reset criteria labels
        for label in self.criteria_labels.values():
            label.config(text="❌", fg=self.colors['error'])
        
        # Clear suggestions
        self.suggestions_text.delete(1.0, tk.END)
    
    def run(self):
        """Start the application"""
        self.window.mainloop()

# Create and run the application
if __name__ == "__main__":
    import random  # Import random here for password generation
    app = PasswordCheckerGUI()
    app.run()