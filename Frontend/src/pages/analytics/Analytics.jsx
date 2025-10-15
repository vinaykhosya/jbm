import React from "react";
import { StatCard } from "../../components/ui/card/Cards";
import MealIcon from "../../svg/MealIcon";
import { PageHeading } from "../../components/ui/PageHeading";
import DonutChart from "../../components/ui/graph/DonutChart";
import GaugeChart from "../../components/ui/graph/GaugeChart";
import CommonDataTable from "../../components/ui/table/CommonTable";
import { Button } from "../../components/ui/button";
import MealAccordion from "./MealAccordian";

const Analytics = () => {
  const data = [
    { label: "Employee", value: 400 },
    { label: "Visitor", value: 26 },
  ];

  const columns = [
    { name: "ID", selector: (row) => row.id },
    { name: "Name", selector: (row) => row.name },
    {
      name: "Type",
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
      name: "Meal Type",
      cell: (row) => (
        <span className="text-xs px-2 py-1 rounded border border-yellow-400 text-yellow-700">
          {row.mealType}
        </span>
      ),
    },
    { name: "Time In", selector: (row) => row.timeIn },
    { name: "Time Out", selector: (row) => row.timeOut },
    { name: "Duration", selector: (row) => row.duration },
    {
      name: "Meal Served",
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
    // {
    //   name: "Action",
    //   cell: () => (
    //     <div className="flex gap-2 text-lg">
    //       <button className="text-blue-500">
    //         <MdEdit />
    //       </button>
    //       <button className="text-red-500">
    //         <MdDelete />
    //       </button>
    //     </div>
    //   ),
    // },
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
    <>
      <PageHeading title="Analytics" className=" mx-5" />
      <div className="grid grid-cols-1 md:grid-cols-12 gap-10 p-4">
        <div className="md:col-span-8 space-y-5">
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-12 gap-6">
            <div className="col-span-7 space-y-5 ">
              <div className="flex gap-6  ">
                <StatCard
                  title="Current Meal Tea"
                  value="500"
                  subValue="0 wins"
                  variant="primary"
                  className="w-full py-4 bg-primary text-white card-bg-image"
                  icon={
                    <MealIcon className="bg-white text-primary p-1 rounded-md" />
                  }
                />
                <StatCard
                  title="User Type"
                  className="w-full"
                  chart={
                    <div className="flex items-center justify-between">
                      <div className="ml-4 text-sm space-y-2">
                        {data.map((item, index) => (
                          <div key={index} className="flex items-center gap-2">
                            <div
                              className="w-3 h-3 rounded-full"
                              style={{
                                backgroundColor:
                                  index === 0 ? "#FFA500" : "#B266FF",
                              }}
                            />
                            <span>{item.label}</span>
                          </div>
                        ))}
                      </div>
                      <DonutChart
                        width={90}
                        height={90}
                        data={data}
                        valueKey="value"
                        labelKey="label"
                        colors={["#FFA500", "#B266FF"]}
                        showTooltip={true}
                      />
                    </div>
                  }
                />
              </div>

              <div className="flex gap-6 ">
                <StatCard
                  title="Pending"
                  value="400"
                  subValue="0 wins"
                  className="w-full"
                  icon={
                    <MealIcon className="bg-lightRed text-darkRed p-1 rounded-md" />
                  }
                />
                <StatCard
                  title="Consumed"
                  value="100"
                  subValue="100"
                  className="w-full"
                  icon={
                    <MealIcon className="bg-lightGreen text-darkGreen flex items-center p-1 rounded-md" />
                  }
                />
              </div>
            </div>
            <div className="col-span-5 h-full">
              <StatCard
                title="Upcoming Meal / Lunch"
                className="w-full"
                chart={
                  <div className="flex flex-col items-center">
                    <GaugeChart
                      width={350}
                      height={150}
                      data={data}
                      colors={["#FFA500", "#B266FF"]}
                      showCenterValue={true}
                    />

                    <div className="flex gap-6 text-sm">
                      <div className="flex items-center gap-1">
                        <div className="w-3 h-3 rounded-full bg-[#FFA500]" />
                        <span>Employee</span>
                      </div>
                      <div className="flex items-center gap-1">
                        <div className="w-3 h-3 rounded-full bg-[#B266FF]" />
                        <span>Visitor</span>
                      </div>
                    </div>
                  </div>
                }
              />
            </div>
          </div>

          <div className="flex justify-between">
            <Button className="text-primary bg-white ">All User</Button>
            <div className="flex gap-5">
              <Button variant="filter">Filter</Button>

              <Button className="bg-primary text-white">Export</Button>
            </div>
          </div>

          <div className=" rounded-lg  overflow-hidden">
            <CommonDataTable columns={columns} data={rowdata} />
          </div>
        </div>

        <div className="md:col-span-4 space-y-5">
          <div className="bg-white rounded-lg shadow p-4">
            <MealAccordion  />
          </div>
        </div>
      </div>
    </>
  );
};

export default Analytics;
