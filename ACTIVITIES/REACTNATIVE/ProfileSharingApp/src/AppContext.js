
import React, { createContext, useState } from 'react';

export const AppContext = createContext();

export default function AppProvider({ children }) {
  const [name, setName] = useState('Jean');
  const [status, setStatus] = useState('Learning React Native');
  const [saving, setSaving] = useState(false);

  const updateProfile = (newName, newStatus) => {
    setSaving(true);

    setTimeout(() => {
      setName(newName);
      setStatus(newStatus);
      setSaving(false);
    }, 1000);
  };

  return (
    <AppContext.Provider
      value={{
        name,
        status,
        saving,
        updateProfile,
      }}
    >
      {children}
    </AppContext.Provider>
  );
}
