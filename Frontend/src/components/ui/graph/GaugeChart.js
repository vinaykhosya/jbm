import React, { useEffect, useRef } from "react";
import * as d3 from "d3";

const GaugeChart = ({
  width = 650,
  height = 150,
  data = [],
  colors = ["#FFA500", "#B266FF"],
  valueKey = "value",
  labelKey = "label",
  showCenterValue = true,
}) => {
  const ref = useRef();

  useEffect(() => {
    if (!data?.length) return;

    const radius = Math.min(width, height * 2) / 2;
    const innerRadius = radius * 0.7;
    const startAngle = -Math.PI;
    const endAngle = 0;

    const svg = d3
      .select(ref.current)
      .attr("width", width)
      .attr("height", height)
      .html("")
      .append("g")
      .attr("transform", `translate(${width / 2}, ${height})`);

    const pie = d3
      .pie()
      .sort(null)
      .startAngle(startAngle)
      .endAngle(endAngle)
      .padAngle(0.03)
      .value((d) => d[valueKey]);

    const arc = d3
      .arc()
      .innerRadius(innerRadius)
      .outerRadius(radius)
      .cornerRadius(8); 

    const colorScale = d3.scaleOrdinal().range(colors);

    const arcs = svg
      .selectAll("path")
      .data(pie(data))
      .enter()
      .append("path")
      .attr("d", arc)
      .attr("fill", (_, i) => colorScale(i))
      .attr("stroke", "#fff")
      .attr("stroke-width", 2);

    if (showCenterValue) {
      const total = data.reduce((sum, d) => sum + d[valueKey], 0);
      svg
        .append("text")
        .attr("text-anchor", "middle")
        .attr("dy", "-0.5em")
        .attr("class", "text-2xl font-semibold")
        .attr("transform", "rotate(-88)") 
        .text(total);
    }
  }, [data, width, height]);

  return <svg ref={ref} className="overflow-visible rotate-90 mt-24" />;
};

export default GaugeChart;
