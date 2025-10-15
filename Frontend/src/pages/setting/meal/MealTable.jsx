import React from 'react'
import CommonDataTable from '../../../components/ui/table/CommonTable';

const MealTable = () => {
      const columns = [
    { name: "Meal ID", selector: (row) => row.id },
    { name: "Meal Name", selector: (row) => row.name },
    {
      name: "Shift",
      cell: (row) => (
        <span
          className={`text-xs px-2 py-1 rounded font-medium ${
            row.type === "Employee"
              ? "bg-orange-100 text-orange-700"
              : "bg-purple-100 text-purple-700"
          }`}
        >
          {row.type}
        </span>
      ),
    },
    {
      name: "Start Time ",
      cell: (row) => (
        <span className="text-xs px-2 py-1 rounded border border-yellow-400 text-yellow-700">
          {row.mealType}
        </span>
      ),
    },
    { name: "End Time ", selector: (row) => row.timeIn },
    { name: "Gap", selector: (row) => row.timeOut },
    { name: "Duration", selector: (row) => row.duration },
    {
      name: "Action",
      cell: (row) => (
        <span
          className={`text-xs px-2 py-1 rounded font-medium ${
            row.mealServed === "Consumed"
              ? "bg-green-100 text-green-700"
              : "bg-red-100 text-red-600"
          }`}
        >
          {row.mealServed}
        </span>
      ),
    },
    
  ];

  const rowdata = [
    {
      id: "42093",
      name: "Manisha",
      type: "Employee",
      mealType: "Tea",
      timeIn: "08:10AM",
      timeOut: "08:20AM",
      duration: "10m",
      mealServed: "Consumed",
    },
    {
      id: "42001",
      name: "Komal",
      type: "Visitor",
      mealType: "Tea",
      timeIn: "08:10AM",
      timeOut: "--",
      duration: "--",
      mealServed: "Pending",
    },
  ];
  return (
    <div>
            <CommonDataTable columns={columns} data={rowdata} />

    </div>
  )
}

export default MealTable;
