
import React, { useContext } from 'react';

import {
  View,
  Text,
  StyleSheet,
} from 'react-native';

import { AppContext } from '../context/AppContext';

export default function HomeTab() {
  const { name, status, saving } = useContext(AppContext);

  return (
    <View style={styles.container}>

      <Text style={styles.title}>My Dashboard</Text>

      <View style={styles.card}>

        <Text style={styles.heading}>Welcome!</Text>

        <Text style={styles.name}>{name}</Text>

        {saving ? (
          <Text style={styles.loading}>Saving...</Text>
        ) : (
          <Text style={styles.status}>{status}</Text>
        )}

      </View>

      <Text style={styles.footer}>
        Your profile information is shared globally.
      </Text>

    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#FFF0F5',
    justifyContent: 'center',
    alignItems: 'center',
    padding: 20,
  },

  title: {
    fontSize: 28,
    fontWeight: 'bold',
    color: '#9D174D',
    marginBottom: 25,
  },

  card: {
    backgroundColor: '#FFFFFF',
    width: '100%',
    padding: 25,
    borderRadius: 20,
    alignItems: 'center',
    elevation: 5,
  },

  heading: {
    fontSize: 18,
    color: '#777',
  },

  name: {
    fontSize: 30,
    fontWeight: 'bold',
    color: '#DB2777',
    marginVertical: 10,
  },

  status: {
    fontSize: 16,
    color: '#555',
  },

  loading: {
    fontSize: 16,
    color: '#E11D48',
    fontWeight: 'bold',
  },

  footer: {
    marginTop: 25,
    color: '#9D174D',
    textAlign: 'center',
  },
});
