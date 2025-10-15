import React, { useState } from "react";
import Filter from "../../../components/ui/Filter";
import { Button } from "../../../components/ui/button";
import { Label } from "../../../components/ui/label";

const MealFilter = ({ close }) => {
  const [formData, setFormData] = useState({
    mealItemName: "",
    category: "Veg",
    quantity: "",
    unit: "",
    minStock: "",
    alert: false,
  });

  const handleChange = (name, value) => {
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const handleSubmit = () => {
    console.log("Submitted:", formData);
  };

  const handleCancel = () => {
    setFormData({
      mealItemName: "",
      category: "Veg",
      quantity: "",
      unit: "",
      minStock: "",
      alert: false,
    });
  };

  return (
    <div className="bg-white p-4 rounded-lg shadow space-y-4  absolute top-52 mt-4 right-7 w-96 text-darkGray font-medium">
      <Button
        className="float-end text-xl cursor-pointer bg-white hover:bg-transparent"
        onClick={close}
      >
        X
      </Button>
      <Filter
        type="input"
        label="Meal Item Name"
        name="mealItemName"
        value={formData.mealItemName}
        onChange={handleChange}
      />

      <Filter
        type="select"
        label="Shift"
        name="shift"
        value={formData.quantity}
        onChange={handleChange}
        options={[
          { label: "Shift A", value: "Shift A" },
          { label: "Shift B", value: "Shift B" },
          { label: "Shift C", value: "Shift C" },
        ]}
      />
      <Label className="pb-0 mb-0">Time Start /End</Label>

      <div className="flex w-full mt-0 gap-2">
        <Filter
          type="select"
          label=""
          name="unit"
          value={formData.unit}
          onChange={handleChange}
          options={[
            { label: "Kg", value: "Kg" },
            { label: "Litres", value: "Litres" },
            { label: "Packets", value: "Packets" },
          ]}
          className="w-full"
        />

        <Filter
          type="select"
          label=""
          name="unit"
          value={formData.unit}
          onChange={handleChange}
          options={[
            { label: "Kg", value: "Kg" },
            { label: "Litres", value: "Litres" },
            { label: "Packets", value: "Packets" },
          ]}
          className="mt-4"
        />
      </div>
      <Filter
        type="select"
        label="Time Between Meals"
        name="Meals"
        value={formData.alert}
        onChange={handleChange}
      />

      <Label className="pb-0 mb-0">Gap</Label>

      <div className="flex w-full mt-0 gap-2">
        <Filter
          type="select"
          label=""
          name="unit"
          value={formData.unit}
          onChange={handleChange}
          options={[
            { label: "Kg", value: "Kg" },
            { label: "Litres", value: "Litres" },
            { label: "Packets", value: "Packets" },
          ]}
          className="w-full"
        />

        <Filter
          type="select"
          label=""
          name="unit"
          value={formData.unit}
          onChange={handleChange}
          options={[
            { label: "Kg", value: "Kg" },
            { label: "Litres", value: "Litres" },
            { label: "Packets", value: "Packets" },
          ]}
          className="mt-4"
        />
      </div>

      <Filter
        type="textarea"
        label="Description(Optional)"
        name="To Meal"
        value={formData.alert}
        onChange={handleChange}
      />
      <div className="flex justify-between gap-4 pt-4">
        <Button variant="outline" onClick={handleCancel} className="px-8">
          Cancel
        </Button>
        <Button onClick={handleSubmit} className="bg-primary text-white px-8">
          Submit
        </Button>
      </div>
    </div>
  );
};

export default MealFilter;
