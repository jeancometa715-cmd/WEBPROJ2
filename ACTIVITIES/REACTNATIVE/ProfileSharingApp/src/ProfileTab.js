
import React, { useContext, useState } from 'react';

import {
  View,
  Text,
  TextInput,
  TouchableOpacity,
  StyleSheet,
} from 'react-native';

import { AppContext } from '../context/AppContext';

export default function ProfileTab() {
  const { name, status, updateProfile, saving } =
    useContext(AppContext);

  const [newName, setNewName] = useState(name);
  const [newStatus, setNewStatus] = useState(status);

  const handleSave = () => {
    if (newName.trim() === '' || newStatus.trim() === '') {
      return;
    }

    updateProfile(newName, newStatus);
  };

  return (
    <View style={styles.container}>

      <Text style={styles.title}>Edit Profile</Text>

      <View style={styles.card}>

        <Text style={styles.label}>Your Name</Text>

        <TextInput
          style={styles.input}
          value={newName}
          onChangeText={setNewName}
          placeholder="Enter your name"
        />

        <Text style={styles.label}>Your Status</Text>

        <TextInput
          style={styles.input}
          value={newStatus}
          onChangeText={setNewStatus}
          placeholder="Enter your status"
        />

        <TouchableOpacity
          style={styles.button}
          onPress={handleSave}
          disabled={saving}
        >
          <Text style={styles.buttonText}>
            {saving ? 'Saving...' : 'Save Profile'}
          </Text>
        </TouchableOpacity>

      </View>

    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#FFF0F5',
    justifyContent: 'center',
    padding: 20,
  },

  title: {
    fontSize: 28,
    fontWeight: 'bold',
    color: '#9D174D',
    textAlign: 'center',
    marginBottom: 25,
  },

  card: {
    backgroundColor: '#FFFFFF',
    padding: 25,
    borderRadius: 20,
    elevation: 5,
  },

  label: {
    fontSize: 16,
    fontWeight: 'bold',
    color: '#9D174D',
    marginBottom: 8,
  },

  input: {
    borderWidth: 1,
    borderColor: '#F9A8D4',
    borderRadius: 10,
    padding: 12,
    marginBottom: 20,
    fontSize: 16,
  },

  button: {
    backgroundColor: '#DB2777',
    padding: 15,
    borderRadius: 12,
    alignItems: 'center',
  },

  buttonText: {
    color: '#FFFFFF',
    fontSize: 16,
    fontWeight: 'bold',
  },
});
