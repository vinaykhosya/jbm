import React, { useState } from "react";
import CreatableSelect from "react-select/creatable";
import { components } from "react-select";

const CheckboxOption = (props) => {
  return (
    <components.Option {...props}>
      <input
        type="checkbox"
        checked={props.isSelected}
        onChange={() => null}
        style={{ marginRight: 8 ,padding:10}}
      />
      {props.label}
    </components.Option>
  );
};

const MultiSelect = () => {
  const [options, setOptions] = useState([
    { value: "Roti", label: "Roti" },
    { value: "Daal", label: "Daal" },
    { value: "Rice", label: "Rice" },
  ]);

  const [selectedOptions, setSelectedOptions] = useState([]);

  const handleChange = (selected) => {
    setSelectedOptions(selected || []);
  };

  const handleCreate = (inputValue) => {
    const newOption = { value: inputValue.toLowerCase(), label: inputValue };
    setOptions((prev) => [...prev, newOption]);
    setSelectedOptions((prev) => [...prev, newOption]);
  };

  return (
    <div style={{ width: 300 }}>
      <CreatableSelect
        isMulti
        closeMenuOnSelect={false}
        hideSelectedOptions={false}
        options={options}
        value={selectedOptions}
        onChange={handleChange}
        onCreateOption={handleCreate}
        placeholder="Select or add options"
        components={{ Option: CheckboxOption }}
        noOptionsMessage={({ inputValue }) => `No option found for "${inputValue}". Press Enter to add.`}
        styles={{
            padding:10,
            
            option: (provided, state) => ({
              ...provided,
              textAlign: 'left', 
              display: 'flex',
              alignItems: 'center',
            }),
            multiValueLabel: (provided) => ({
              ...provided,
              textAlign: 'left',
            }),
          }}
      />
    </div>
  );
};

export default MultiSelect;
