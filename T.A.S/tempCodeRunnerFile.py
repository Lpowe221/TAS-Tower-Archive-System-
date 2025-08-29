    def create_new_entry(self):
        entry_name = simpledialog.askstring("Create New Entry", "Enter the name of the new entry:")
        if entry_name:
            entry_filename = os.path.join(self.entries_dir, f"{entry_name}.txt")
            if not os.path.exists(entry_filename):
                with open(entry_filename, 'w') as file:
                    file.write("DESCRIPTION:\n")
                self.entries_listbox.insert(tk.END, entry_name)
                self.entries_listbox.selection_clear(0, tk.END)
                self.entries_listbox.selection_set(tk.END)
                self.entries_listbox.event_generate("<<ListboxSelect>>")
            else:
                messagebox.showerror("Error", "Entry already exists!")