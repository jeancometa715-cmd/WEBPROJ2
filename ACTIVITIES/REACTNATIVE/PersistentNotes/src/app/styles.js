
import { StyleSheet } from 'react-native';

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#FFF0F5',
    padding: 20,
    paddingTop: 60,
  },

  title: {
    fontSize: 30,
    fontWeight: 'bold',
    color: '#8E3565',
    marginBottom: 10,
  },

  subtitle: {
    fontSize: 15,
    color: '#95647D',
    marginBottom: 25,
  },

  input: {
    backgroundColor: '#FFFFFF',
    borderWidth: 1,
    borderColor: '#E8B6D0',
    borderRadius: 12,
    padding: 15,
    fontSize: 16,
    marginBottom: 12,
  },

  addButton: {
    backgroundColor: '#C04A85',
    padding: 15,
    borderRadius: 12,
    alignItems: 'center',
    marginBottom: 25,
  },

  addButtonText: {
    color: '#FFFFFF',
    fontSize: 16,
    fontWeight: 'bold',
  },

  noteItem: {
    backgroundColor: '#FFFFFF',
    padding: 18,
    borderRadius: 12,
    marginBottom: 12,
    elevation: 2,
  },

  noteText: {
    fontSize: 16,
    color: '#543448',
    marginBottom: 15,
  },

  buttonContainer: {
    flexDirection: 'row',
    justifyContent: 'flex-end',
    gap: 10,
  },

  editButton: {
    backgroundColor: '#9B70C4',
    paddingVertical: 9,
    paddingHorizontal: 18,
    borderRadius: 8,
  },

  deleteButton: {
    backgroundColor: '#E66B8F',
    paddingVertical: 9,
    paddingHorizontal: 18,
    borderRadius: 8,
  },

  buttonText: {
    color: '#FFFFFF',
    fontWeight: 'bold',
  },

  emptyText: {
    textAlign: 'center',
    color: '#95647D',
    fontSize: 16,
    marginTop: 30,
  },
});

export default styles;
