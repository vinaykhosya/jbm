import React from "react";
import Chart from "react-apexcharts";

const generateDates = (start, count) => {
  const datesArray = [];
  for (let i = 0; i < count; i++) {
    const d = new Date(start);
    d.setDate(start.getDate() + i);
    datesArray.push(
      d.toLocaleDateString("en-GB", { day: "2-digit", month: "short" })
    );
  }
  return datesArray;
};

const startDate = new Date();
startDate.setDate(startDate.getDate() - 3);
const dates = generateDates(startDate, 7);

const meals = [
  "Total",
  "Evening Meal 3",
  "Evening Meal 2",
  "Evening Meal 1",
  "Afternoon Meal 3",
  "Afternoon Meal 2",
  "Afternoon Meal 1",
  "Morning Meal 3",
  "Morning Meal 2",
  "Morning Meal 1",
];

const todayFormatted = new Date().toLocaleDateString("en-GB", {
  day: "2-digit",
  month: "short",
});
const todayIndex = dates.findIndex((d) => d === todayFormatted);

const colorConfig = {
  seriesColors: ["#dedede", "#f3fbf7", "#e6f0ff"],
  // fillColors: ['#88E788', '#D3D3D3', '#90D5FF', '#F8F8F8', '#0566FC1A'],
  dataLabelColors: ["#000000"],
  strokeColors: ["#FFFFFF"],
  gridColors: ["#F3F4F5"],
};

const series = meals.map((meal) => ({
  name: meal,
  data: dates.map((date, idx) => {
    const status =
      idx === todayIndex
        ? "today"
        : idx === todayIndex - 1
        ? "yesterday"
        : idx === todayIndex + 1
        ? "tomorrow"
        : idx > todayIndex + 1
        ? "future"
        : "past";

    return {
      x: date,
      y: idx > todayIndex ? null : 400,
      status,
    };
  }),
}));

const options = {
  colors: colorConfig.seriesColors,
  fill: {
    type: "solid",
    colors: colorConfig.fillColors,
    opacity: 1,
  },
  dataLabels: {
    enabled: true,
    style: {
      colors: colorConfig.dataLabelColors,
    },
  },
  chart: {
    type: "heatmap",
    toolbar: { show: false },
  },
  plotOptions: {
    heatmap: {
      radius: 0,
      enableShades: false,
      colorScale: {
        ranges: [],
        inverse: true,
      },
      fill: {
        colors: [
          ({ seriesIndex, dataPointIndex }) => {
            const status = series[seriesIndex].data[dataPointIndex]?.status;

            return {
              today: "#88E788",
              yesterday: "#D3D3D3",
              tomorrow: "#90D5FF",
              future: "#F0F0F0",
              past: "#0566FC1A",
            }[status];
          },
        ],
      },
    },
  },
  stroke: {
    width: 15,
    colors: colorConfig.strokeColors,
  },
  grid: {
    row: {
      colors: colorConfig.gridColors,
      opacity: 0.5,
    },
    padding: {
      // top: 10,
       right: 20,
      // bottom: 20,
     left: 20,
    },
  },
  xaxis: {
    type: "category",
    categories: dates.map((d, i) => (i === todayIndex ? `${d}\n` : d)),
    labels: {
      style: { fontSize: "14px", colors: "#595a5b" },
    },
  },
  yaxis: {
    labels: {
      style: { colors: "#595a5b", fontSize: "14px", fontWeight: 500 },
    },
  },
  title: {
    text: "Meal Type",
    align: "center",
    style: { fontSize: "18px", colors: "#ffff" },
  },
};

const Timeline = () => {
  return (
    <div className="relative px-8 py-4 bg-white rounded-lg">
      <div className="absolute left-0 flex flex-col items-start h-full ">
        <div
          className="text-sm font-semibold text-primary bg-lightPrimary mb-2 border-2 border-lightborder rounded-md py-4 px-2"
          style={{
            writingMode: "vertical-rl",
            transform: "rotate(180deg)",
            position: "absolute",
            top: "130px",
            left: "10px",
          }}
        >
          Shift A
        </div>

        <div
          className="text-sm font-semibold text-primary bg-lightPrimary rounded-md mb-2 border-2 border-lightborder py-4 px-2"
          style={{
            writingMode: "vertical-rl",
            transform: "rotate(180deg)",
            position: "absolute",
            top: "330px",
            left: "8px",
          }}
        >
          Shift B
        </div>

        <div
          className="text-sm font-semibold text-primary bg-lightPrimary border-2 border-lightborder rounded-md py-4 px-2 text-center "
          style={{
            writingMode: "vertical-rl",
            transform: "rotate(180deg)",
            position: "absolute",
            top: "540px",
            left: "4px",
          }}
        >
          Shift C
        </div>
      </div>
      <Chart
        options={options}
        series={series}
        type="heatmap"
        height={800}
        width="100%"
      />
    </div>
  );
};

export default Timeline;
