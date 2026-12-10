
import AsyncStorage from '@react-native-async-storage/async-storage';

const STORAGE_KEY = '@my_notes';

export const saveNotes = async (notes) => {
  try {
    const jsonValue = JSON.stringify(notes);
    await AsyncStorage.setItem(STORAGE_KEY, jsonValue);
  } catch (error) {
    console.log('Error saving notes:', error);
    throw error;
  }
};

export const getNotes = async () => {
  try {
    const jsonValue = await AsyncStorage.getItem(STORAGE_KEY);

    return jsonValue != null ? JSON.parse(jsonValue) : [];
  } catch (error) {
    console.log('Error retrieving notes:', error);
    throw error;
  }
};
