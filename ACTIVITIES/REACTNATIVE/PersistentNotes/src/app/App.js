
import React, { useState, useEffect } from 'react';

import {
  View,
  Text,
  TextInput,
  TouchableOpacity,
  FlatList,
  Alert,
} from 'react-native';

import {
  saveNotes,
  getNotes,
} from './StorageService';

import NoteItem from './NoteItem';
import styles from './styles';

export default function App() {
  const [notes, setNotes] = useState([]);
  const [input, setInput] = useState('');
  const [editingId, setEditingId] = useState(null);
  const [loading, setLoading] = useState(true);

  // READ: Load saved notes when the app starts
  useEffect(() => {
    const loadNotes = async () => {
      try {
        const savedNotes = await getNotes();
        setNotes(savedNotes);
      } catch (error) {
        Alert.alert('Error', 'Unable to load saved notes.');
      } finally {
        setLoading(false);
      }
    };

    loadNotes();
  }, []);

  // CREATE and UPDATE: Save notes to AsyncStorage
  const handleSave = async () => {
    if (!input.trim()) {
      Alert.alert('Notice', 'Please enter a note.');
      return;
    }

    let updatedNotes;

    if (editingId !== null) {
      // UPDATE
      updatedNotes = notes.map((note) =>
        note.id === editingId
          ? { ...note, text: input.trim() }
          : note
      );
    } else {
      // CREATE
      const newNote = {
        id: Date.now().toString(),
        text: input.trim(),
      };

      updatedNotes = [...notes, newNote];
    }

    try {
      await saveNotes(updatedNotes);
      setNotes(updatedNotes);
      setInput('');
      setEditingId(null);
    } catch (error) {
      Alert.alert('Error', 'Unable to save your note.');
    }
  };

  // EDIT: Select an existing note
  const handleEdit = (note) => {
    setInput(note.text);
    setEditingId(note.id);
  };

  // DELETE: Remove a note
  const handleDelete = async (id) => {
    const updatedNotes = notes.filter(
      (note) => note.id !== id
    );

    try {
      await saveNotes(updatedNotes);
      setNotes(updatedNotes);
    } catch (error) {
      Alert.alert('Error', 'Unable to delete your note.');
    }
  };

  if (loading) {
    return (
      <View style={styles.container}>
        <Text>Loading your notes...</Text>
      </View>
    );
  }

  return (
    <View style={styles.container}>
      <Text style={styles.title}>
        My Notes 📝
      </Text>

      <Text style={styles.subtitle}>
        Your personal notes, saved on your device.
      </Text>

      <TextInput
        style={styles.input}
        placeholder="Write your note here..."
        value={input}
        onChangeText={setInput}
      />

      <TouchableOpacity
        style={styles.addButton}
        onPress={handleSave}
      >
        <Text style={styles.addButtonText}>
          {editingId !== null ? 'Update Note' : 'Add Note'}
        </Text>
      </TouchableOpacity>

      <FlatList
        data={notes}
        keyExtractor={(item) => item.id}
        renderItem={({ item }) => (
          <NoteItem
            note={item}
            onEdit={handleEdit}
            onDelete={handleDelete}
          />
        )}
        ListEmptyComponent={
          <Text style={styles.emptyText}>
            No notes yet. Add your first note!
          </Text>
        }
      />
    </View>
  );
}
