import React, { useState } from "react";
import Filter from "../../../components/ui/Filter"; 
import { Button } from "../../../components/ui/button";

const MealItemFilter = ({close}) => {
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
      <Button className="float-end text-xl cursor-pointer bg-white hover:bg-transparent" onClick={close}>X</Button>
      <Filter
        type="input"
        label="Meal Item Name"
        name="mealItemName"
        value={formData.mealItemName}
        onChange={handleChange}
      />

      <div className="mb-4">
        <label className="block mb-1  font-medium ">Category</label>
        <div className="flex ">
          {["Veg", "Non-Veg"].map((cat) => (
            <button
              key={cat}
              onClick={() => handleChange("category", cat)}
              className={`px-4 py-1 rounded-full  font-medium ${
                formData.category === cat
                  ? cat === "Veg"
                    ? "bg-green-100 text-green-600 border border-green-500"
                    : "bg-red-100 text-red-600 border border-red-500"
                  : "bg-gray-100 text-gray-500"
              }`}
            >
              {cat}
            </button>
          ))}
        </div>
      </div>

      <Filter
        type="select"
        label="Quantity"
        name="quantity"
        value={formData.quantity}
        onChange={handleChange}
        options={[
          { label: "1", value: "1" },
          { label: "2", value: "2" },
          { label: "3", value: "3" },
        ]}
      />

      <Filter
        type="select"
        label="Unit"
        name="unit"
        value={formData.unit}
        onChange={handleChange}
        options={[
          { label: "Kg", value: "Kg" },
          { label: "Litres", value: "Litres" },
          { label: "Packets", value: "Packets" },
        ]}
      />

      <Filter
        type="input"
        label="Min Stock"
        name="minStock"
        value={formData.minStock}
        onChange={handleChange}
      />

      <Filter
        type="switch"
        label="Alert"
        name="alert"
        value={formData.alert}
        onChange={handleChange}
      />

      <div className="flex justify-between gap-4 pt-4">
        <Button variant="outline" onClick={handleCancel}>Cancel</Button>
        <Button onClick={handleSubmit} className="bg-primary text-white">Submit</Button>
      </div>
    </div>
  );
};

export default MealItemFilter;
